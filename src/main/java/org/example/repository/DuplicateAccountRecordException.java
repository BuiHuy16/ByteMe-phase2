package org.example.repository;

public class DuplicateAccountRecordException extends AccountRepositoryException {
    public DuplicateAccountRecordException(Throwable cause) {
        super(cause);
    }
}
