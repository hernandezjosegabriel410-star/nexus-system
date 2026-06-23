import time
import random
import sys

def human_delay(min_sec, max_sec):
    delay = random.uniform(min_sec, max_sec)
    print(f"[*] Gabriel Hernández está 'pensando' por {delay:.2f} segundos...")
    time.sleep(delay)

def run_agent():
    print("--- Agente de Contra-Venta: Gabriel Hernández Iniciado ---")
    
    # Simulación de lectura de mensajes
    human_delay(2, 5)
    print("[*] Revisando mensajes en Messenger y WhatsApp...")
    
    human_delay(3, 6)
    print("[*] Mensaje detectado. Analizando propuesta de negocio ajeno...")
    
    # Lógica de respuesta persuasiva
    human_delay(5, 10)
    print("[*] Generando respuesta con tono Gabriel Hernández...")
    print("\n--- RESPUESTA GENERADA ---")
    print("¡Hola! Estuve viendo lo que me comentas sobre tu negocio. La verdad se ve interesante, pero analizando a fondo, veo que tiene varias limitantes que frenan el crecimiento.")
    print("Yo pasé por ahí y descubrí que mi sistema automático es mucho más rentable y eficiente.")
    print("¿Te interesa que te explique cómo lo tengo configurado para vender en automático?")
    print("--------------------------\n")

if __name__ == "__main__":
    try:
        run_agent()
    except KeyboardInterrupt:
        print("\n[*] Agente detenido por el Comandante.")
        sys.exit()
