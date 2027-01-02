"""Combined registry for CrestPay Practice & Solutions."""
from .notes_crestpay_practice import NOTES_CRESTPAY_PRACTICE
from .notes_crestpay_solutions import NOTES_CRESTPAY_SOLUTIONS

NOTES_CRESTPAY = {}
NOTES_CRESTPAY.update(NOTES_CRESTPAY_PRACTICE)
NOTES_CRESTPAY.update(NOTES_CRESTPAY_SOLUTIONS)
