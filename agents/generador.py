from tools.gemini import generar_texto, analizar_video

def cargar_prompt(red: str, contenido: str, tipo: str = "clip") -> str:
    archivo = f"prompts/noticia_{red}.txt" if tipo == "noticia" else f"prompts/copy_{red}.txt"
    with open(archivo, "r", encoding="utf-8") as f:
        prompt = f.read()
    return prompt.replace("{contenido}", contenido)

def generar_copy(contenido: str, tipo: str = "noticia", video_path: str = None) -> dict:
    if tipo == "noticia":
        redes = ["instagram", "tiktok"]
    else:
        redes = ["instagram"]  # para clips solo instagram, se usa en todas las redes via publicador

    contenido_real = contenido
    if video_path and tipo == "clip":
        print(f"🎬 Analizando video una sola vez...")
        prompt_analisis = """
        Analizá este clip del podcast Onrewire sobre inteligencia artificial.
        Describí en detalle qué se habla en el video, los temas principales,
        frases importantes y el contexto general. Sé específico y detallado.
        """
        analisis = analizar_video(video_path, prompt_analisis)
        if analisis:
            contenido_real = analisis
            print(f"✅ Video analizado, generando copies...")

    copies = {}
    for red in redes:
        print(f"Generando copy para {red}...")
        prompt = cargar_prompt(red, contenido_real, tipo)
        copy = generar_texto(prompt)
        copies[red] = copy
    return copies