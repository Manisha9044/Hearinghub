# utils.py or services.py

from .models import HearingAidModel, HearingTest

def recommend_hearing_aids_for_test(hearing_test):
    if not hearing_test.min_gain or not hearing_test.max_gain:
        return HearingAidModel.objects.none()  # Can't recommend without gain range

    min_required = hearing_test.min_gain
    max_required = hearing_test.max_gain

    # Filter models where the hearing aid can handle the required gain range
    compatible_models = HearingAidModel.objects.filter(
        min_gain__lte=min_required,
        max_gain__gte=max_required
    )

    # Optional: Filter by severity if needed
    if hearing_test.hearing_loss_range:
        # You can customize further if you tag hearing aids with severity range
        pass

    return compatible_models
