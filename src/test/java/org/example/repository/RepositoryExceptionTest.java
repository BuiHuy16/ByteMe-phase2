package org.example.repository;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertInstanceOf;
import static org.junit.jupiter.api.Assertions.assertSame;

class RepositoryExceptionTest {
    @Test void accountRepositoryExceptionPreservesCause() {
        var cause = new RuntimeException("persistence failure");

        var exception = new AccountRepositoryException(cause);

        assertSame(cause, exception.getCause());
    }

    @Test void duplicateAccountRecordExceptionPreservesCauseAndRepositoryContract() {
        var cause = new RuntimeException("duplicate record");

        var exception = new DuplicateAccountRecordException(cause);

        assertSame(cause, exception.getCause());
        assertInstanceOf(AccountRepositoryException.class, exception);
    }
}
