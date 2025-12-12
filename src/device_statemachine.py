from transitions import State
from transitions.extensions import GraphMachine as Machine

class StateMachine(object):

    # Define states
    states = [
        State(name="connected"),
        State(name="idle"),
        State(name="downlink"),
        State(name="uplink"),
        State(name="paging"),
        State(name="psm"),
    ]

    def __init__(self):

        # Timers
        self.t3324 = 0
        self.t3412 = 0
        self.rrc_inactivity_timer = 0

        # Initialize the state machine
        self.machine = Machine(
            model=self,
            states=StateMachine.states,
            initial="connected",
            ignore_invalid_triggers=True,
            before_state_change=self._before_any_transition
        )

        # ---------------------------
        # Transitions
        # ---------------------------

        # Connected -->
        # also restart timers T3324 and T3412
        self.machine.add_transition(
            trigger="rrc_inactivity_expired_event",
            source="connected",
            dest="idle",
            after="restart_timers",
        )

        self.machine.add_transition(
            trigger="ul_data_available_event",
            source="connected",
            dest="uplink",
        )

        # DL data available can be from paging → connected or connected → downlink
        self.machine.add_transition(
            trigger="dl_data_available_event",
            source="paging",
            dest="connected",
            before="before_check_dl_data_event",
        )
        self.machine.add_transition(
            trigger="dl_data_available_event",
            source="connected",
            dest="downlink",
            before="before_check_dl_data_event",
        )

        # Downlink -->
        self.machine.add_transition(
            trigger="dl_data_transfer_event",
            source="downlink",
            dest="connected",
            after="restart_rrc_timer",
        )

        # Uplink -->
        self.machine.add_transition(
            trigger="ul_data_transfer_event",
            source="uplink",
            dest="connected",
            after="restart_rrc_timer",
        )

        # Idle -->
        self.machine.add_transition(
            trigger="t3324_expired_event",
            source="idle",
            dest="psm",
        )
        self.machine.add_transition(
            trigger="edrx_expired_event",
            source="idle",
            dest="paging",
        )
        self.machine.add_transition(
            trigger="ul_packet_generated_with_grant_event",
            source="idle",
            dest="paging",
        )

        # Paging -->
        self.machine.add_transition(
            trigger="ul_grant_rejected",
            source="paging",
            dest="psm",
        )
        self.machine.add_transition(
            trigger="ul_grant_received_event",
            source="paging",
            dest="connected",
            before="before_ul_grant_received_event",
        )
        self.machine.add_transition(
            trigger="dl_data_unavailable_event",
            source="paging",
            dest="idle",
        )

        # PSM -->
        self.machine.add_transition(
            trigger="t3412_expired_event",
            source="psm",
            dest="paging",
            after="restart_timers",
        )
        self.machine.add_transition(
            trigger="ul_packet_generated_with_grant_event",
            source="psm",
            dest="paging",
        )

    # -------------------------
    # Action Methods
    # -------------------------

    def restart_timers(self):
        self.t3324 = 0
        self.t3412 = 0
        print("Timers T3324 and T3412 restarted")

    def restart_rrc_timer(self):
        self.rrc_inactivity_timer = 0
        print("RRC inactivity timer restarted")

    # -------------------------
    # Before-event callbacks
    # -------------------------

    def before_check_dl_data_event(self, *args, **kwargs):
        print(f"Running dl_data_available_event from {self.state}")

    def before_ul_grant_received_event(self, *args, **kwargs):
        print(f"Running ul_grant_received_event from {self.state}")

    def _before_any_transition(self, *args, **kwargs):
        print(f"[Transition] {self.state} → (after transition)")



    # -------------------------
    # Timer tick placeholder
    # -------------------------

    async def tick(self, time: int = 1):
        # Update timers here
        pass
