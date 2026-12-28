from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import UUID, uuid4

from ingestguard.models.document_state import DocumentState

@dataclass
class DocumentVersion:
    document_id: UUID
    version_number: int
    version_id: UUID = field(default_factory=uuid4)
    state: DocumentState = DocumentState.RECEIVED
    created_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    updated_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    revision: int = 0

    def __post_init__(self):
        if self.version_number < 1:
            raise ValueError("version_number must be at least 1")