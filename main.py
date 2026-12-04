import discord
from discord.ext import commands
from discord import app_commands
import os

CODICE_SERVER = "1jnhu8ba"

# IL TUO ID UTENTE - A TE ARRIVANO I DM DELLO STAFF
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
        # Manda il codice SOLO IN DM a chi ha premuto, NON nel canale
        try:
            await interaction.user.send(
                f"🔑 **Ecco il tuo codice Emilia RP:**\n`{CODICE_SERVER}`"
            )
            await interaction.response.send_message(
                "✅ Controlla i tuoi DM! Ti ho mandato il codice.",
                ephemeral=True
            )
        except discord.Forbidden:
            await interaction.response.send_message(
                "❌ Non riesco a mandarti il DM! Apri i DM con il bot e riprova.",
                ephemeral=True
            )

    @discord.ui.button(label="Richiedi Staff", style=discord.ButtonStyle.danger, custom_id="btn_staff_emilia")
    async def staff(self, interaction: discord.Interaction, button: discord.ui.Button):
        # Manda DM SOLO A TE, NIENTE nel canale
        try:
            owner = await bot.fetch_user(STAFF_USER_ID)
            await owner.send(
                f"🚨 **RICHIESTA STAFF - Emilia RP**\n"
                f"Utente: {interaction.user.mention} (`{interaction.user.id}`)\n"
                f"Nome: {interaction.user.name}\n"
                f"Canale: #{interaction.channel.name}\n"
                f"Server: {interaction.guild.name if interaction.guild else 'DM'}"
            )
            await interaction.response.send_message(
                "✅ Ho mandato un DM allo staff! Ti contatteranno a breve.",
                ephemeral=True
            )
        except Exception as e:
            print(f"Errore DM staff: {e}")
            await interaction.response.send_message(
                "❌ Non riesco a contattare lo staff.",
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
