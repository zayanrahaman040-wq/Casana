import discord
from discord.ext import commands
from discord import app_commands
import os

CODICE_SERVER = "1jnhu8ba"
STAFF_ROLE_ID = 1543324063987015765

GIF_ON = "https://cdn.discordapp.com/attachments/1578022478637301800/1578187084051779787/SERVERONLINE-ezgif.com-video-to-gif-converter_1.gif?ex=6b1348c2&is=6b11f742&hm=b59a03841dbbd5e71cd5fb15c9db494d15cfeabc72a233d109d86a9a9066cebc&"
GIF_OFF = "https://cdn.discordapp.com/attachments/1360621904402055299/1517513449872298004/ezgif.com-optimize.gif?ex=6b12b888&is=6b116708&hm=767331839362bcaa7fd6ef03befce58d799ced5154c4ffd742737ab2f4bb22fa&"

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

class StatusView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Codice?", style=discord.ButtonStyle.success, custom_id="btn_codice_emilia")
    async def codice(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(
            f"🔑 **Ecco il tuo codice Emilia RP:**\n`{CODICE_SERVER}`",
            ephemeral=True
        )

    @discord.ui.button(label="Richiedi Staff", style=discord.ButtonStyle.danger, custom_id="btn_staff_emilia")
    async def staff(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.channel.send(f"<@&{STAFF_ROLE_ID}> 🚨 {interaction.user.mention} ha richiesto assistenza!")
        await interaction.response.send_message(
            "✅ Staff avvisato! Ti contatteranno a breve.",
            ephemeral=True
        )

@bot.event
async def on_ready():
    print(f"Online come {bot.user}")
    bot.add_view(StatusView())
    try:
        await bot.tree.sync()
        print("Slash commands sincronizzati")
    except Exception as e:
        print(e)

@bot.tree.command(name="status", description="Apri o chiudi il server Emilia RP")
@app_commands.describe(status="Scegli on per aprire, off per chiudere")
@app_commands.choices(status=[
    app_commands.Choice(name="on", value="on"),
    app_commands.Choice(name="off", value="off"),
])
async def status(interaction: discord.Interaction, status: app_commands.Choice[str]):
    if status.value == "on":
        embed = discord.Embed(
            title="Emilia RP - Sessione Online",
            description="Il server è ora online!\n\nSe non sai come collegarti, utilizza il ticket per avere un'assistenza immediata oppure clicca entra nel server.\n\nBuon divertimento e buon Roleplay!",
            color=discord.Color.green()
        )
        embed.set_image(url=GIF_ON)
        await interaction.response.send_message(embed=embed, view=StatusView())

    elif status.value == "off":
        embed = discord.Embed(
            title="Emilia RP - Sessione Chiusa",
            description="Il server è ora offline.\n\nGrazie a tutti per aver giocato con noi!\nCi vediamo alla prossima sessione.\n\nBuona serata e buon Roleplay!",
            color=discord.Color.red()
        )
        embed.set_image(url=GIF_OFF)
        await interaction.response.send_message(embed=embed)

bot.run(TOKEN)
