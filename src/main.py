from src.device_statemachine import StateMachine
from pathlib import Path

def main():
    # Example usage
    nbiot_device = StateMachine()

    # Simulate DL data available
    nbiot_device.dl_data_available_event()
    print("Current state:", nbiot_device.state)

    # Simulate DL data transfer
    nbiot_device.dl_data_transfer_event()
    print("Current state:", nbiot_device.state)

    # Simulate RRC inactivity
    nbiot_device.rrc_inactivity_expired_event()
    print("Current state:", nbiot_device.state)

    # Simulate T3324 expiration
    nbiot_device.t3324_expired_event()
    print("Current state:", nbiot_device.state)

    # Simulate T3412 expiration
    nbiot_device.t3412_expired_event()
    print("Current state:", nbiot_device.state)

    # Simulate UL grant received
    nbiot_device.ul_grant_received_event()
    print("Current state:", nbiot_device.state)

    file_path = Path("graphs/state_machine.dot")
    
    if not file_path.exists():
        nbiot_device.machine.get_graph().draw(f"{file_path}", prog='dot')


if __name__ == "__main__":
    main()
