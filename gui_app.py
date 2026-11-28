"""Desktop GUI launcher for Payment Velocity Analyzer."""

from finforensic_core.gui import launch
from finforensic_payment_velocity.velocity import analyze

if __name__ == "__main__":
    launch("Payment Velocity Analyzer", analyze, db_path="finforensic-payment-velocity-cases.db")
