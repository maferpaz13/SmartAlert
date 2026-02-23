from Observer import AlertSystem
from Departament import Department

def run_simulation():
    smart_alert = AlertSystem()

    ventas = Department("Ventas", "email")
    it = Department("Soporte Técnico", "sms")

    smart_alert.subscribe(ventas)
    smart_alert.subscribe(it)

    print("SISTEMA SMART-ALERT: Detectando anomalía...")
    smart_alert.notify_all("Fallo crítico en el servidor de base de datos.")

if __name__ == "__main__":
    run_simulation()