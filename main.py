from UI.menu_principal import MenuPrincipal

def main():
    
    try:
        MenuPrincipal().mostrar()
    except KeyboardInterrupt:
        print("\n👋 Sistema interrumpido por el usuario.")
    except Exception as e:
        print(f"\n💥 Error crítico: {e}")

if __name__ == "__main__":
    main()