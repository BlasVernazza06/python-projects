import json
from re import A

ARCHIVO_TAREAS = "tasks.json"

def cargar_tareas():
    try:
        with open(ARCHIVO_TAREAS, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def mostrar_tareas(tareas): 
    if not tareas:
        print("No hay tareas registradas")

    print("\n--- LISTA DE TAREAS ---")
    for t in tareas:
        estado = "[✓]" if t.get("completada") else "[ ]"
        print(f"ID #{t['id']} {estado} {t['titulo']}")

def guardar_tareas(tareas):
    with open(ARCHIVO_TAREAS, "w", encoding="utf-8") as archivo:
        json.dump(tareas, archivo, indent=4, ensure_ascii=True)

def agregar_tarea(tareas):
    task = input("Introduce una tarea: ")

    if not task: 
        print("la tarea no puede estar vacia")
        return
    
    nuevo_id = max([t["id"] for t in tareas], default=0) + 1

    nueva_tarea= {
        "id": nuevo_id,
        "titulo": task, 
        "completada": False 
    }
    tareas.append(nueva_tarea)
    guardar_tareas(tareas)
    print(f"Tarea: {task} agregada con exito")

def eliminar_tarea(tareas):
    mostrar_tareas(tareas)
    if not tareas:
        print("No hay tareas almacenadas para poder eliminar")
        return

    try:
        user_task_id = int(input("Introduce la tarea que quieres eliminar: "))
    except ValueError:
        print("Por favor, ingrese un numero valido")
        return

    for t in tareas:
        if t["id"] == user_task_id:
            tareas.remove(t)
            guardar_tareas(tareas)
            print(f"Haz eliminado '{t['titulo']}' de tus tareas")
            return
    print("No se ha encontrado la tarea que deseas eliminar")
            
def completar_tarea(tareas):
    mostrar_tareas(tareas)

    if not tareas:
        print("No hay tareas que marcar como completadas")
        return

    try:
        user_task_to_complete_index = int(input("Introduce que tareas quieres completar: "))
    except ValueError: 
        print("Por Favor, ingrese un numero valido")
        return
    
    for t in tareas:
        if t['id'] == user_task_to_complete_index:
            if t['completada']:
                print("Tu tarea ya estaba completada")
            else:
                t['completada'] = True
                guardar_tareas(tareas)
                print(f"Haz marcado '{t['titulo']}' como completada")
            return
    print(f"No se encontro ninguna tarea con el ID #{user_task_to_complete_index}")

def mostrar_menu():
    print("\n--- GESTOR DE TAREAS CLI ---")
    print("1. Mostrar tareas")
    print("2. Agregar tarea")
    print("3. Completar tarea")
    print("4. Eliminar tarea")
    print("5. Salir")

def main():
    while True: 
        tareas = cargar_tareas()
        mostrar_menu()
        opcion = input("Elige una opcion (1-5): ")

        if opcion == "1":
            mostrar_tareas(tareas)
            # Aquí implementaremos mostrar tareas
            pass
        elif opcion == "2":
            agregar_tarea(tareas)
            # Aquí implementaremos agregar tarea
            pass
        elif opcion == "3":
            completar_tarea(tareas)
            # Aquí implementaremos completar tarea
            pass
        elif opcion == "4":
            eliminar_tarea(tareas)
            # Aquí implementaremos eliminar tarea
            pass
        elif opcion == "5":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")

if __name__ == "__main__":
    main()