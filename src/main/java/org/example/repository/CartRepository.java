package org.example.repository;

import org.springframework.data.jpa.repository.Query;

import org.springframework.data.jpa.repository.QueryHints;

import org.springframework.data.jpa.repository.Lock;

import jakarta.persistence.QueryHint;

import jakarta.persistence.LockModeType;

import org.example.entity.Cart;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;

public interface CartRepository extends JpaRepository<Cart, Long> {
    @Lock(LockModeType.PESSIMISTIC_WRITE)
    @QueryHints(@QueryHint(name = "jakarta.persistence.lock.timeout", value = "0"))
    @Query("select c from Cart c where c.userId = :userId")
    Optional<Cart> findByUserIdForUpdate(Long userId);

    Optional<Cart> findByUserId(Long userId);

    default void saveChanges(Cart cart) {
        saveAndFlush(cart);
    }
}
