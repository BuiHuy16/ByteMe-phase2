package org.example.service;

import java.util.Objects;
import java.util.List;
import org.example.dto.*;
import org.example.entity.AccountStatus;
import org.example.repository.AccountRepository;
import org.example.repository.AccountRepositoryException;
import org.example.repository.DuplicateAccountRecordException;
import org.example.common.ApiError;
import org.example.shared.api.Role;
import org.springframework.stereotype.Service;

@Service
public class RegisterService {
    private final AccountRepository repository;
    private final PasswordHasher passwords;

    public RegisterService(AccountRepository repository, PasswordHasher passwords) {
        this.repository = repository;
        this.passwords = passwords;
    }

    public AccountRecord register(RegisterCommand command) {
        String name = AuthValidation.text(command.fullName(), "fullName", 150);
        String email = AuthValidation.email(command.email());
        String phone = AuthValidation.phone(command.phone());
        AuthValidation.password(command.password(), "password", 8);
        AuthValidation.password(command.confirmPassword(), "confirmPassword", 8);
        if (!Objects.equals(command.password(), command.confirmPassword()))
            throw new AuthFailure("PASSWORD_MISMATCH", "Mật khẩu xác nhận không khớp.", List.of(new ApiError.FieldError("confirmPassword", "Phải trùng password.")));
        boolean duplicate;
        try {
            duplicate = repository.existsByEmailOrPhone(email, phone);
        } catch (DuplicateAccountRecordException e) {
            throw duplicateAccount(e);
        } catch (AccountRepositoryException e) {
            throw new AccountPersistenceException(e);
        }
        if (duplicate) throw new DuplicateAccountException();

        var input = new NewCustomer(name, email, phone, passwords.hash(command.password()));
        AccountRecord result;
        try {
            result = repository.createCustomer(input);
        } catch (DuplicateAccountRecordException e) {
            throw duplicateAccount(e);
        } catch (AccountRepositoryException e) {
            throw new AccountPersistenceException(e);
        }
        if (result.role() != Role.CUSTOMER || result.status() != AccountStatus.ACTIVE)
            throw new AccountPersistenceException(new IllegalStateException("Repository vi phạm createCustomer"));
        return result;
    }

    private static DuplicateAccountException duplicateAccount(DuplicateAccountRecordException cause) {
        var failure = new DuplicateAccountException();
        failure.initCause(cause);
        return failure;
    }
}
