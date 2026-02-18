import uuid
from django.db import models


class OfficialDataset(models.Model):
    """
    Represents a registered official infrastructure dataset source.
    This does NOT store individual assets — it stores metadata
    about the dataset itself.
    """

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    name = models.CharField(max_length=255)

    source_url = models.URLField(
        help_text="Original source location of the dataset (API, CSV, portal, etc.)"
    )

    data_owner = models.CharField(
        max_length=255,
        help_text="Authority responsible for publishing this dataset"
    )

    update_frequency = models.CharField(
        max_length=100,
        help_text="e.g. daily, monthly, quarterly, yearly"
    )

    license = models.CharField(
        max_length=255,
        help_text="Usage license for this dataset (e.g. CC-BY-4.0)"
    )

    geographic_coverage = models.CharField(
        max_length=255,
        help_text="Country or region covered by the dataset"
    )

    last_ingested_at = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.name
    
class RawSourceSnapshot(models.Model):
    """
    Stores raw ingested dataset payload for auditability.
    """

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    dataset = models.ForeignKey(
        OfficialDataset,
        on_delete=models.CASCADE,
        related_name="snapshots"
    )

    ingested_at = models.DateTimeField(auto_now_add=True)

    original_format = models.CharField(
        max_length=100,
        help_text="e.g. csv, geojson, api-json"
    )

    checksum = models.CharField(
        max_length=128,
        help_text="SHA-256 hash of raw dataset"
    )

    raw_payload = models.JSONField(
        help_text="Original unmodified dataset content"
    )

    class Meta:
        ordering = ["-ingested_at"]    