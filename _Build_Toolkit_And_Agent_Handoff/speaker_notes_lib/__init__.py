"""Combined registry of Instructor Speaker Notes across all 28 NovaPay & CrestPay notebooks."""

from .notes_mod1_2 import NOTES_MOD1_2
from .notes_mod3_4 import NOTES_MOD3_4
from .notes_mod5_7 import NOTES_MOD5_7
from .notes_crestpay import NOTES_CRESTPAY

ALL_NOTES = {}
ALL_NOTES.update(NOTES_MOD1_2)
ALL_NOTES.update(NOTES_MOD3_4)
ALL_NOTES.update(NOTES_MOD5_7)
ALL_NOTES.update(NOTES_CRESTPAY)

assert len(ALL_NOTES) == 28, f"Expected 28 notebooks, got {len(ALL_NOTES)}"
