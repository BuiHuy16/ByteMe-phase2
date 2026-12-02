package org.example.service;

import org.example.dto.LoginCommand;
import org.example.dto.RegisterCommand;
import org.example.repository.AccountRepository;
import org.example.repository.AccountRepositoryException;
import org.example.repository.DuplicateAccountRecordException;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertSame;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

class AuthServiceExceptionMappingTest {
    private AccountRepository repository;
    private PasswordHasher passwords;
    private RegisterService registerService;

    @BeforeEach
    void setUp() {
        repository = mock(AccountRepository.class);
        passwords = mock(PasswordHasher.class);
        when(passwords.hash(anyString())).thenReturn("hashed-password");
        registerService = new RegisterService(repository, passwords);
    }

    @Test
    void registerMapsDuplicateRepositorySignalToExistingServiceException() {
        var repositoryFailure = new DuplicateAccountRecordException(new RuntimeException("duplicate row"));
        when(repository.existsByEmailOrPhone("user@example.com", "0900000001")).thenReturn(false);
        when(repository.createCustomer(any())).thenThrow(repositoryFailure);

        var exception = assertThrows(DuplicateAccountException.class,
                () -> registerService.register(command()));

        assertEquals("Email hoặc số điện thoại đã tồn tại.", exception.getMessage());
        assertSame(repositoryFailure, exception.getCause());
    }

    @Test
    void registerKeepsPrecheckDuplicateBehavior() {
        when(repository.existsByEmailOrPhone("user@example.com", "0900000001")).thenReturn(true);

        var exception = assertThrows(DuplicateAccountException.class,
                () -> registerService.register(command()));

        assertEquals("Email hoặc số điện thoại đã tồn tại.", exception.getMessage());
        assertNull(exception.getCause());
    }

    @Test
    void registerMapsExistsFailureToPersistenceException() {
        var repositoryFailure = new AccountRepositoryException(new RuntimeException("exists failed"));
        when(repository.existsByEmailOrPhone("user@example.com", "0900000001")).thenThrow(repositoryFailure);

        var exception = assertThrows(AccountPersistenceException.class,
                () -> registerService.register(command()));

        assertSame(repositoryFailure, exception.getCause());
    }

    @Test
    void registerMapsCreateFailureToPersistenceException() {
        var repositoryFailure = new AccountRepositoryException(new RuntimeException("create failed"));
        when(repository.existsByEmailOrPhone("user@example.com", "0900000001")).thenReturn(false);
        when(repository.createCustomer(any())).thenThrow(repositoryFailure);

        var exception = assertThrows(AccountPersistenceException.class,
                () -> registerService.register(command()));

        assertSame(repositoryFailure, exception.getCause());
    }

    @Test
    void loginMapsLookupFailureToPersistenceException() {
        var repositoryFailure = new AccountRepositoryException(new RuntimeException("lookup failed"));
        when(repository.findCredentialByEmail("user@example.com")).thenThrow(repositoryFailure);
        var loginService = new LoginService(repository, passwords, mock(TokenIssuer.class));

        var exception = assertThrows(AccountPersistenceException.class,
                () -> loginService.login(new LoginCommand("user@example.com", "Secret123!")));

        assertSame(repositoryFailure, exception.getCause());
    }

    @Test
    void registerDoesNotMapPasswordHasherFailure() {
        var hashingFailure = new IllegalStateException("hash failed");
        when(repository.existsByEmailOrPhone("user@example.com", "0900000001")).thenReturn(false);
        when(passwords.hash("Secret123!")).thenThrow(hashingFailure);

        var exception = assertThrows(IllegalStateException.class,
                () -> registerService.register(command()));

        assertSame(hashingFailure, exception);
    }

    private static RegisterCommand command() {
        return new RegisterCommand("Customer Name", "user@example.com", "0900000001",
                "Secret123!", "Secret123!");
    }
}
