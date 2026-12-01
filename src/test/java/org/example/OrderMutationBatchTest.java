package org.example;

import java.time.*;
import java.math.BigDecimal;
import java.util.*;
import org.example.common.BusinessException;
import org.example.entity.*;
import org.example.repository.OrderRepository;
import org.example.service.*;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

class OrderMutationBatchTest {
    final OrderRepository repository=mock(OrderRepository.class);
    final FoodService foods=mock(FoodService.class);
    final OrderService orders=new OrderService(repository,mock(CartService.class),foods,Clock.systemUTC());
    Order pending(int extra) {
        var o=OrderServiceTest.order(OrderType.DINE_IN,OrderStatus.PENDING);
        o.getItems().add(OrderItem.builder().order(o).foodId(1L).quantity(extra).foodName("same food").unitPrice(BigDecimal.TEN).build());
        when(repository.findByIdForUpdate(1001L)).thenReturn(Optional.of(o));return o;
    }
    @Test void cancellationAggregatesRepeatedFoodAndLocksOrderBeforeOneRelease() {
        var order=pending(3);orders.cancel(4,1001);var sequence=inOrder(repository,foods);
        sequence.verify(repository).findByIdForUpdate(1001L);sequence.verify(foods).releaseStocks(Map.of(1L,5));
        assertEquals(OrderStatus.CANCELLED,order.getStatus());verify(repository,never()).findById(1001L);
    }
    @Test void releaseFailureLeavesStatusAndCancellationTimestampUnchanged() {
        var order=pending(3);doThrow(BusinessException.invalid("VALIDATION_ERROR","overflow")).when(foods).releaseStocks(Map.of(1L,5));
        assertThrows(BusinessException.class,()->orders.cancel(4,1001));assertEquals(OrderStatus.PENDING,order.getStatus());assertNull(order.getCancelledAt());
    }
    @Test void quantityAggregationOverflowRejectsBeforeFoodMutation() {
        var order=pending(Integer.MAX_VALUE);
        assertEquals("VALIDATION_ERROR",assertThrows(BusinessException.class,()->orders.cancel(4,1001)).code());
        verifyNoInteractions(foods);assertEquals(OrderStatus.PENDING,order.getStatus());
    }
}
