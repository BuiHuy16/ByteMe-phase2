package org.example;

import java.math.BigDecimal;
import java.util.*;
import org.example.common.BusinessException;
import org.example.entity.Food;
import org.example.repository.*;
import org.example.service.FoodService;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;
import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

class FoodBatchStockTest {
    final FoodRepository repository=mock(FoodRepository.class);
    final FoodService service=new FoodService(repository,mock(CategoryRepository.class));
    Food food(long id,int stock,String status) {
        return Food.builder().id(id).name("food"+id).categoryId(1L).price(BigDecimal.TEN).stockQuantity(stock).status(status).build();
    }
    Map<Long,Integer> reversed() {var q=new LinkedHashMap<Long,Integer>();q.put(2L,3);q.put(1L,2);return q;}
    @ParameterizedTest @ValueSource(strings={"missing","inactive","insufficient"})
    void laterRowFailureDoesNotMutateEarlierManagedRow(String reason) {
        var first=food(1,10,"ACTIVE");var second=food(2,reason.equals("insufficient")?0:10,reason.equals("inactive")?"INACTIVE":"ACTIVE");
        when(repository.findAllByIdForUpdate(List.of(1L,2L))).thenReturn(reason.equals("missing")?List.of(first):List.of(first,second));
        var error=assertThrows(BusinessException.class,()->service.reserveStocks(reversed()));
        assertEquals(switch(reason){case "missing"->"FOOD_NOT_FOUND";case "inactive"->"FOOD_UNAVAILABLE";default->"INSUFFICIENT_STOCK";},error.code());
        assertEquals(10,first.getStockQuantity());assertEquals(reason.equals("insufficient")?0:10,second.getStockQuantity());
        verify(repository).findAllByIdForUpdate(List.of(1L,2L));verifyNoMoreInteractions(repository);
    }
    @Test void reserveLocksSortedIdsOnceAndReturnsImmutableSnapshots() {
        var first=food(1,10,"ACTIVE");var second=food(2,10,"ACTIVE");
        when(repository.findAllByIdForUpdate(List.of(1L,2L))).thenReturn(List.of(first,second));
        var snapshots=service.reserveStocks(reversed());assertEquals(8,first.getStockQuantity());assertEquals(7,second.getStockQuantity());
        first.setName("changed later");assertEquals("food1",snapshots.get(1L).name());
        assertThrows(UnsupportedOperationException.class,()->snapshots.clear());verify(repository).findAllByIdForUpdate(List.of(1L,2L));
    }
    @Test void releasePermitsInactiveButOverflowDoesNotPartiallyMutate() {
        var first=food(1,10,"INACTIVE");var second=food(2,Integer.MAX_VALUE,"ACTIVE");
        when(repository.findAllByIdForUpdate(List.of(1L,2L))).thenReturn(List.of(first,second));
        assertEquals("VALIDATION_ERROR",assertThrows(BusinessException.class,()->service.releaseStocks(reversed())).code());
        assertEquals(10,first.getStockQuantity());assertEquals(Integer.MAX_VALUE,second.getStockQuantity());
        when(repository.findAllByIdForUpdate(List.of(1L))).thenReturn(List.of(first));service.releaseStocks(Map.of(1L,2));assertEquals(12,first.getStockQuantity());
    }
    @Test void invalidQuantityRejectedBeforeDatabaseAccessAndEmptyBatchIsNoop() {
        for(int quantity:new int[]{0,-1})assertEquals("VALIDATION_ERROR",assertThrows(BusinessException.class,()->service.reserveStocks(Map.of(1L,quantity))).code());
        assertTrue(service.reserveStocks(Map.of()).isEmpty());service.releaseStocks(Map.of());verifyNoInteractions(repository);
    }
}
