package org.example.repository;

import java.sql.SQLException;
import org.example.dto.NewCustomer;
import org.example.entity.AccountStatus;
import org.example.entity.User;
import org.example.shared.api.Role;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;
import org.mockito.ArgumentCaptor;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertSame;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class MySqlAccountRepositoryTest {
    private UserRepository users;
    private MySqlAccountRepository repository;

    @BeforeEach
    void setUp() {
        users = mock(UserRepository.class);
        repository = new MySqlAccountRepository(users);
    }

    @Test
    void existsFailureUsesRepositoryExceptionAndPreservesCause() {
        var failure = new RuntimeException("exists failed");
        when(users.existsByEmailOrPhone("user@example.com", "0900000001")).thenThrow(failure);

        var exception = assertThrows(AccountRepositoryException.class,
                () -> repository.existsByEmailOrPhone("user@example.com", "0900000001"));

        assertSame(failure, exception.getCause());
    }

    @Test
    void credentialLookupFailureUsesRepositoryExceptionAndPreservesCause() {
        var failure = new RuntimeException("lookup failed");
        when(users.findByEmail("user@example.com")).thenThrow(failure);

        var exception = assertThrows(AccountRepositoryException.class,
                () -> repository.findCredentialByEmail("user@example.com"));

        assertSame(failure, exception.getCause());
    }

    @ParameterizedTest
    @ValueSource(strings = {"uq_users_email", "uq_users_phone"})
    void createCustomerDetectsMySqlDuplicateAndPreservesCause(String constraint) {
        var sql = new SQLException("Duplicate entry for " + constraint, "23000", 1062);
        var failure = new RuntimeException("save failed", sql);
        when(users.saveAndFlush(any(User.class))).thenThrow(failure);

        var exception = assertThrows(DuplicateAccountRecordException.class,
                () -> repository.createCustomer(customer()));

        assertSame(failure, exception.getCause());
    }

    @Test
    void createCustomerOtherFailureUsesGeneralRepositoryException() {
        var sql = new SQLException("Other persistence failure", "HY000", 1205);
        var failure = new RuntimeException("save failed", sql);
        when(users.saveAndFlush(any(User.class))).thenThrow(failure);

        var exception = assertThrows(AccountRepositoryException.class,
                () -> repository.createCustomer(customer()));

        assertFalse(exception instanceof DuplicateAccountRecordException);
        assertSame(failure, exception.getCause());
    }

    @Test
    void createCustomerKeepsEntityAndResultMapping() {
        when(users.saveAndFlush(any(User.class))).thenAnswer(invocation -> {
            User row = invocation.getArgument(0);
            row.setId(42L);
            return row;
        });

        var result = repository.createCustomer(customer());

        var rows = ArgumentCaptor.forClass(User.class);
        verify(users).saveAndFlush(rows.capture());
        User row = rows.getValue();
        assertEquals("Customer Name", row.getFullName());
        assertEquals("customer@example.com", row.getEmail());
        assertEquals("0900000001", row.getPhone());
        assertEquals("hashed-password", row.getPasswordHash());
        assertEquals("CUSTOMER", row.getRole());
        assertEquals("ACTIVE", row.getStatus());
        assertEquals("42", result.id());
        assertEquals(Role.CUSTOMER, result.role());
        assertEquals(AccountStatus.ACTIVE, result.status());
    }

    private static NewCustomer customer() {
        return new NewCustomer("Customer Name", "customer@example.com", "0900000001", "hashed-password");
    }
}
