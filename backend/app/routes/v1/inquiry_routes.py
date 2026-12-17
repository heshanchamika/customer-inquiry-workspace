from uuid import UUID

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Query,
    status,
)
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.enums.inquiry.status_enum import InquiryStatus
from app.models.staff import Staff
from app.routes.dependencies.auth import get_current_staff
from app.schemas.inquiry_schema import (
    InquiryCreate,
    InquiryResponse,
    InquiryStatusUpdate,
)
from app.services.inquiry_service import (
    InquiryForbiddenError,
    InquiryNotFoundError,
    InvalidStatusTransitionError,
    change_inquiry_status,
    create_inquiry,
    get_inquiry,
    list_inquiries,
)

router = APIRouter()


@router.post(
    "",
    response_model=InquiryResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_inquiry_endpoint(
    payload: InquiryCreate,
    db: Session = Depends(get_db),
    current_staff: Staff = Depends(get_current_staff),
):
    return create_inquiry(
        db=db,
        customer_name=payload.customer_name,
        email=payload.email,
        phone=payload.phone,
        subject=payload.subject,
        description=payload.description,
        assigned_staff_id=current_staff.id,
    )


@router.get(
    "",
    response_model=list[InquiryResponse],
)
def get_inquiries_endpoint(
    search: str | None = Query(default=None, max_length=255),
    status_filter: InquiryStatus | None = Query(
        default=None,
        alias="status",
    ),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=5, ge=1, le=100),
    db: Session = Depends(get_db),
    current_staff: Staff = Depends(get_current_staff),
):
    return list_inquiries(
        db=db,
        current_staff=current_staff,
        search=search,
        status_filter=status_filter,
        skip=skip,
        limit=limit,
    )


@router.get(
    "/{inquiry_id}",
    response_model=InquiryResponse,
)
def get_inquiry_endpoint(
    inquiry_id: UUID,
    db: Session = Depends(get_db),
    current_staff: Staff = Depends(get_current_staff),
):
    try:
        return get_inquiry(
            db=db,
            inquiry_id=inquiry_id,
            current_staff=current_staff,
        )

    except InquiryNotFoundError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        )

    except InquiryForbiddenError as error:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(error))


@router.patch(
    "/{inquiry_id}/status",
    response_model=InquiryResponse,
)
def update_inquiry_status_endpoint(
    inquiry_id: UUID,
    payload: InquiryStatusUpdate,
    db: Session = Depends(get_db),
    current_staff: Staff = Depends(get_current_staff),
):
    try:
        return change_inquiry_status(
            db=db,
            inquiry_id=inquiry_id,
            new_status=payload.status,
            current_staff=current_staff,
        )

    except InquiryNotFoundError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        ) from error

    except InvalidStatusTransitionError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error),
        ) from error

    except InquiryForbiddenError as error:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(error),
        ) from error
