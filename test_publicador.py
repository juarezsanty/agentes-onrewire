import asyncio
from tools.publicador import publicar

async def test():
    resultado = await publicar(
    formato="Reel",
    redes=["Instagram", "TikTok"],
    copy="Video de prueba del sistema agéntico Onrewire 🤖 #IA #Podcast",
    publicar_ahora=False,
    fecha="2026-10-28",
    hora="09:00"
)
    print(f"\nResultado: {resultado}")

asyncio.run(test())