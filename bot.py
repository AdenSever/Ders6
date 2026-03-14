import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True 

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'✅ {bot.user} çevrimiçi! Dünyayı kurtarmaya hazır.')

@bot.command()
async def trash(ctx):
    """Plastik üretimi hakkında bilgi verir"""
    mesaj = "🌍 **Plastik Kirliliği:** Dünyada her yıl yaklaşık 300 milyon ton plastik üretiliyor. Bu, neredeyse tüm insanlığın toplam ağırlığına eşittir!"
    await ctx.send(mesaj)

@bot.command()
async def animals(ctx):
    """Hayvanlar üzerindeki etkiyi anlatır"""
    mesaj = "🐢 **Hayvanlar Tehdit Altında:** Her yıl yaklaşık 1 milyon deniz kuşu ve 100 bin deniz memelisi plastik kirliliği yüzünden ölüyor."
    await ctx.send(mesaj)

@bot.command()
async def disintegrate(ctx):
    """Maddelerin yok olma sürelerini listeler"""
    liste = (
        "⏳ **Doğada Yok Olma Süreleri:**\n"
        "- Plastik Şişe: 450 yıl\n"
        "- Sigara İzmariti: 10-15 yıl\n"
        "- Cam Şişe: 4000 yıl\n"
        "- Alüminyum Kutu: 200 yıl"
    )
    await ctx.send(liste)


bot.run('MTQ3NDExMTg3MjI5MzY2NjkxOQ.GW9nO8.FmnxFILvq0Iur-kFGZ7me8uRlYq57HyYTouCk8')
