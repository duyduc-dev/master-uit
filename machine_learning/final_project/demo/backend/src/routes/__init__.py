from . import calculator, health, probe

# routers registered by main.py
routers = [health.router, calculator.router, probe.router]
