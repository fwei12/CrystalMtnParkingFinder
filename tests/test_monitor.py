from unittest.mock import Mock

from parking_tracker.monitor import ParkingMonitor


def test_target_car_availability_is_detected():
    events = [{"start": "2026-03-22", "className": "fc-available", "rv": {}}]

    assert ParkingMonitor._is_target_available(events, "2026-03-22") is True


def test_target_rv_availability_is_detected():
    events = [{"start": "2026-03-22", "className": "fc-unavailable", "rv": {"className": "fc-available"}}]

    assert ParkingMonitor._is_target_available(events, "2026-03-22") is True


def test_sold_out_target_is_not_available():
    events = [{"start": "2026-03-22", "className": "fc-unavailable", "rv": {"className": "fc-unavailable"}}]

    assert ParkingMonitor._is_target_available(events, "2026-03-22") is False


def test_missing_target_is_not_available():
    events = [{"start": "2026-03-23", "className": "fc-available", "rv": {}}]

    assert ParkingMonitor._is_target_available(events, "2026-03-22") is False


def test_api_request_is_parsed_without_browser():
    response = Mock()
    response.json.return_value = [{"start": "2025-03-22", "className": "fc-available", "rv": {}}]
    session = Mock()
    session.get.return_value = response

    monitor = ParkingMonitor(session=session)
    assert monitor.check_availability() is True
    session.get.assert_called_once()
    response.raise_for_status.assert_called_once()
