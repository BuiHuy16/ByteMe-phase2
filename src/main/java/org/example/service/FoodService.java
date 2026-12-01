package org.example.service;

import lombok.RequiredArgsConstructor;
import org.example.common.BusinessException;
import org.example.dto.FoodDto;
import org.example.dto.FoodRequest;
import org.example.entity.Food;
import org.example.repository.CategoryRepository;
import org.example.repository.FoodRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.Collection;
import java.util.List;
import java.util.Map;
import java.util.LinkedHashMap;
import java.util.Collections;
import java.util.function.Function;
import java.util.stream.Collectors;

@Service
@RequiredArgsConstructor
public class FoodService {

    private static final String ACTIVE = "ACTIVE";

    private final FoodRepository foodRepository;
    private final CategoryRepository categoryRepository;

    @Transactional(readOnly = true)
    public List<FoodDto> getActiveFoods(Long categoryId) {
        if (categoryId != null) requireCategory(categoryId);
        return foodRepository.findActive(categoryId).stream().map(FoodDto::fromEntity).toList();
    }

    @Transactional(readOnly = true)
    public FoodDto getFoodById(Long id) {
        Food food = findFood(id);
        if (!ACTIVE.equals(food.getStatus())) {
            throw foodNotFound();
        }
        return FoodDto.fromEntity(food);
    }

    @Transactional(readOnly = true)
    public List<FoodDto> searchFoods(String keyword, Long categoryId) {
        if (keyword == null || keyword.trim().isEmpty() || keyword.trim().length() > 100) {
            throw BusinessException.invalid("VALIDATION_ERROR", "Từ khóa phải có từ 1 đến 100 ký tự.");
        }

        if (categoryId != null) requireCategory(categoryId);
        return foodRepository.searchActive(escapeLike(keyword.trim()), categoryId).stream()
                .map(FoodDto::fromEntity).toList();
    }

    @Transactional
    public FoodDto createFood(FoodRequest request) {
        requireCategory(request.categoryId());

        String name = request.name().trim();
        if (foodRepository.existsByName(name)) {
            throw duplicateName();
        }

        Food food = Food.builder()
                .categoryId(request.categoryId())
                .name(name)
                .description(request.description())
                .price(request.price())
                .imageUrl(request.imageUrl())
                .stockQuantity(request.stockQuantity() != null ? request.stockQuantity() : 0)
                .status(request.status() != null ? request.status() : ACTIVE)
                .build();
        return FoodDto.fromEntity(foodRepository.save(food));
    }

    @Transactional
    public FoodDto updateFood(Long id, FoodRequest request) {
        Food food = findFoodLocked(id);
        requireCategory(request.categoryId());

        String name = request.name().trim();
        if (foodRepository.existsByNameAndIdNot(name, id)) {
            throw duplicateName();
        }

        food.setCategoryId(request.categoryId());
        food.setName(name);
        food.setDescription(request.description());
        food.setPrice(request.price());
        food.setImageUrl(request.imageUrl());
        if (request.stockQuantity() != null) food.setStockQuantity(request.stockQuantity());
        if (request.status() != null) food.setStatus(request.status());
        return FoodDto.fromEntity(food);
    }

    @Transactional
    public void deleteFood(Long id) {
        findFoodLocked(id).setStatus("INACTIVE");
    }


    @Transactional(readOnly = true)
    public FoodDto getAvailableFood(long id) {
        Food food = findFood(id);
        requireActive(food);
        return FoodDto.fromEntity(food);
    }

    @Transactional(readOnly = true)
    public Map<Long, FoodDto> findByIds(Collection<Long> ids) {
        return foodRepository.findAllById(ids).stream()
                .map(FoodDto::fromEntity)
                .collect(Collectors.toMap(FoodDto::id, Function.identity()));
    }


    @Transactional
    public FoodDto reserveStock(long id, int quantity) {
        return reserveStocks(Map.of(id, quantity)).get(id);
    }

    @Transactional
    public void releaseStock(long id, int quantity) {
        releaseStocks(Map.of(id, quantity));
    }

    @Transactional
    public Map<Long, FoodDto> reserveStocks(Map<Long, Integer> quantities) {
        Map<Long, Food> locked = lockFoods(quantities);
        // Validate every managed row before mutating any of them.
        locked.forEach((id, food) -> {
            requireActive(food);
            if (food.getStockQuantity() < quantities.get(id)) {
                throw BusinessException.conflict("INSUFFICIENT_STOCK", "Món \"" + food.getName() + "\" không đủ tồn kho.");
            }
        });
        Map<Long, FoodDto> snapshots = new LinkedHashMap<>();
        locked.forEach((id, food) -> {
            food.setStockQuantity(food.getStockQuantity() - quantities.get(id));
            snapshots.put(id, FoodDto.fromEntity(food));
        });
        return Collections.unmodifiableMap(snapshots);
    }

    @Transactional
    public void releaseStocks(Map<Long, Integer> quantities) {
        Map<Long, Food> locked = lockFoods(quantities);
        Map<Long, Integer> resultingStock = new LinkedHashMap<>();
        locked.forEach((id, food) -> {
            try {
                resultingStock.put(id, Math.addExact(food.getStockQuantity(), quantities.get(id)));
            } catch (ArithmeticException overflow) {
                throw BusinessException.invalid("VALIDATION_ERROR", "Số lượng quá lớn.");
            }
        });
        // Inactive food can still receive a stock release; no partial update on overflow.
        locked.forEach((id, food) -> food.setStockQuantity(resultingStock.get(id)));
    }

    private Map<Long, Food> lockFoods(Map<Long, Integer> quantities) {
        quantities.forEach((id, quantity) -> {
            if (id == null || id <= 0 || quantity == null || quantity <= 0)
                throw BusinessException.invalid("VALIDATION_ERROR", "Món và số lượng phải hợp lệ.");
        });
        if (quantities.isEmpty()) return Map.of();
        List<Long> ids = quantities.keySet().stream().sorted().toList();
        Map<Long, Food> byId = foodRepository.findAllByIdForUpdate(ids).stream()
                .collect(Collectors.toMap(Food::getId, Function.identity()));
        Map<Long, Food> ordered = new LinkedHashMap<>();
        for (Long id : ids) ordered.put(id, java.util.Optional.ofNullable(byId.get(id)).orElseThrow(FoodService::foodNotFound));
        return ordered;
    }

    private Food findFoodLocked(long id) {
        return foodRepository.findAllByIdForUpdate(List.of(id)).stream().findFirst().orElseThrow(FoodService::foodNotFound);
    }

    private Food findFood(long id) {
        return foodRepository.findById(id).orElseThrow(FoodService::foodNotFound);
    }

    private void requireCategory(Long categoryId) {
        if (!categoryRepository.existsById(categoryId)) {
            throw BusinessException.notFound("CATEGORY_NOT_FOUND", "Không tìm thấy danh mục.");
        }
    }

    private static void requireActive(Food food) {
        if (!ACTIVE.equals(food.getStatus())) {
            throw BusinessException.conflict("FOOD_UNAVAILABLE", "Món \"" + food.getName() + "\" đã ngừng bán.");
        }
    }

    private static BusinessException foodNotFound() {
        return BusinessException.notFound("FOOD_NOT_FOUND", "Không tìm thấy món ăn.");
    }

    private static BusinessException duplicateName() {
        return BusinessException.conflict("FOOD_NAME_CONFLICT", "Tên món ăn đã tồn tại trong thực đơn.");
    }

    private static String escapeLike(String keyword) {
        return keyword.replace("!", "!!").replace("%", "!%").replace("_", "!_");
    }
}
