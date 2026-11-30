"""Per-request service factories wired with their collaborators."""

from datetime import timedelta
from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.api.dependencies.providers import (
    get_access_token_service,
    get_code_hasher,
    get_email_sender,
    get_password_hasher,
)
from app.core.config import Settings, get_settings
from app.db.session import get_session
from app.notifications.email_sender import EmailSender
from app.security.access_tokens import AccessTokenService
from app.security.one_time_codes import OneTimeCodeHasher
from app.security.password_hasher import PasswordHasher
from app.services.auth.login import LoginService
from app.services.auth.password_reset import PasswordResetService
from app.services.auth.registration import RegistrationService
from app.services.auth.session_tokens import SessionTokenService
from app.services.auth.verification_codes import VerificationCodeService
from app.services.contact_service import ContactService
from app.services.lease_service import LeaseService
from app.services.maintenance_service import MaintenanceService
from app.services.payment_service import PaymentService
from app.services.property_service import PropertyService
from app.services.staff_service import StaffService
from app.services.user_service import UserService

SessionDep = Annotated[Session, Depends(get_session)]
SettingsDep = Annotated[Settings, Depends(get_settings)]
EmailSenderDep = Annotated[EmailSender, Depends(get_email_sender)]
PasswordHasherDep = Annotated[PasswordHasher, Depends(get_password_hasher)]
CodeHasherDep = Annotated[OneTimeCodeHasher, Depends(get_code_hasher)]
AccessTokensDep = Annotated[AccessTokenService, Depends(get_access_token_service)]


def provide_code_service(
    session: SessionDep, settings: SettingsDep, hasher: CodeHasherDep, sender: EmailSenderDep
) -> VerificationCodeService:
    """Build the verification code service."""
    return VerificationCodeService(
        session, hasher, sender, settings.otp_ttl_minutes, settings.otp_max_attempts
    )


def provide_token_service(
    session: SessionDep, settings: SettingsDep, access_tokens: AccessTokensDep
) -> SessionTokenService:
    """Build the session token service."""
    return SessionTokenService(
        session,
        access_tokens,
        access_lifetime=timedelta(minutes=settings.access_token_minutes),
        refresh_lifetime=timedelta(days=settings.refresh_token_days),
    )


CodeServiceDep = Annotated[VerificationCodeService, Depends(provide_code_service)]
TokenServiceDep = Annotated[SessionTokenService, Depends(provide_token_service)]


def provide_registration_service(
    session: SessionDep, hasher: PasswordHasherDep, codes: CodeServiceDep
) -> RegistrationService:
    """Build the registration service."""
    return RegistrationService(session, hasher, codes)


def provide_login_service(
    session: SessionDep,
    hasher: PasswordHasherDep,
    codes: CodeServiceDep,
    tokens: TokenServiceDep,
) -> LoginService:
    """Build the login service."""
    return LoginService(session, hasher, codes, tokens)


def provide_password_reset_service(
    session: SessionDep,
    hasher: PasswordHasherDep,
    codes: CodeServiceDep,
    tokens: TokenServiceDep,
) -> PasswordResetService:
    """Build the password reset service."""
    return PasswordResetService(session, hasher, codes, tokens)


def provide_user_service(session: SessionDep) -> UserService:
    """Build the user service."""
    return UserService(session)


def provide_property_service(session: SessionDep) -> PropertyService:
    """Build the property service."""
    return PropertyService(session)


def provide_lease_service(session: SessionDep) -> LeaseService:
    """Build the lease service."""
    return LeaseService(session)


def provide_payment_service(session: SessionDep) -> PaymentService:
    """Build the payment service."""
    return PaymentService(session)


def provide_maintenance_service(session: SessionDep) -> MaintenanceService:
    """Build the maintenance service."""
    return MaintenanceService(session)


def provide_staff_service(session: SessionDep) -> StaffService:
    """Build the staff service."""
    return StaffService(session)


def provide_contact_service(
    session: SessionDep, settings: SettingsDep, sender: EmailSenderDep
) -> ContactService:
    """Build the contact service."""
    return ContactService(session, sender, settings.contact_inbox)


RegistrationServiceDep = Annotated[RegistrationService, Depends(provide_registration_service)]
LoginServiceDep = Annotated[LoginService, Depends(provide_login_service)]
PasswordResetServiceDep = Annotated[PasswordResetService, Depends(provide_password_reset_service)]
UserServiceDep = Annotated[UserService, Depends(provide_user_service)]
PropertyServiceDep = Annotated[PropertyService, Depends(provide_property_service)]
LeaseServiceDep = Annotated[LeaseService, Depends(provide_lease_service)]
PaymentServiceDep = Annotated[PaymentService, Depends(provide_payment_service)]
MaintenanceServiceDep = Annotated[MaintenanceService, Depends(provide_maintenance_service)]
StaffServiceDep = Annotated[StaffService, Depends(provide_staff_service)]
ContactServiceDep = Annotated[ContactService, Depends(provide_contact_service)]
