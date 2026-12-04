import discord
from discord.ext import commands
from discord import app_commands
import os

CODICE_SERVER = "1jnhu8ba"

# QUESTO ORA E' IL TUO ID UTENTE, NON IL RUOLO!
STAFF_USER_ID = 1543324063987015765

GIF_ONLINE = "https://cdn.discordapp.com/attachments/1577795621241233521/1578330285223714846/3dgifmaker36952.gif"
GIF_OFFLINE = "https://cdn.discordapp.com/attachments/1577795621241233521/1578330268249362543/3dgifmaker04266.gif"

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

class StatusView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Codice?", style=discord.ButtonStyle.success, custom_id="btn_codice_emilia")
    async def codice(self, interaction: discord.Interaction, button: discord.ui.Button):
        # 1. Manda il codice a chi ha premuto
        await interaction.response.send_message(
            f"🔑 **Ecco il tuo codice Emilia RP:**\n`{CODICE_SERVER}`",
            ephemeral=True
        )

        # 2. Manda DM a TE per dirti chi l'ha chiesto
        try:
            owner = await bot.fetch_user(STAFF_USER_ID)
            await owner.send(
                f"🔑 **Qualcuno ha chiesto il codice!**\n"
                f"Utente: {interaction.user.mention} (`{interaction.user.id}`)\n"
                f"Nome: {interaction.user.name}\n"
                f"Canale: #{interaction.channel.name}\n"
                f"Server: {interaction.guild.name if interaction.guild else 'DM'}"
            )
        except Exception as e:
            print(f"Non riesco a mandare DM per il codice: {e}")

    @discord.ui.button(label="Richiedi Staff", style=discord.ButtonStyle.danger, custom_id="btn_staff_emilia")
    async def staff(self, interaction: discord.Interaction, button: discord.ui.Button):
        # Manda DM a TE, non al ruolo
        try:
            owner = await bot.fetch_user(STAFF_USER_ID)
            await owner.send(
                f"🚨 **RICHIESTA STAFF - Emilia RP**\n"
                f"Utente: {interaction.user.mention} (`{interaction.user.id}`)\n"
                f"Nome: {interaction.user.name}\n"
                f"Canale: #{interaction.channel.name} - {interaction.channel.jump_url}\n"
                f"Server: {interaction.guild.name if interaction.guild else 'DM'}\n"
                f"Clicca qui per scrivergli: <@{interaction.user.id}>"
            )
            await interaction.response.send_message(
                "✅ Staff avvisato in DM! Ti contatteranno a breve.",
                ephemeral=True
            )
        except Exception as e:
            print(f"Errore DM staff: {e}")
            await interaction.response.send_message(
                "❌ Non riesco a contattare lo staff in DM. Riprova più tardi.",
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
        embed.set_image(url=GIF_ONLINE)
        await interaction.response.send_message(embed=embed, view=StatusView())

    elif status.value == "off":
        embed = discord.Embed(
            title="Emilia RP - Sessione Chiusa",
            description="Il server è ora offline.\n\nGrazie a tutti per aver giocato con noi!\nCi vediamo alla prossima sessione.\n\nBuona serata e buon Roleplay!",
            color=discord.Color.red()
        )
        embed.set_image(url=GIF_OFFLINE)
        await interaction.response.send_message(embed=embed)

bot.run(TOKEN)
