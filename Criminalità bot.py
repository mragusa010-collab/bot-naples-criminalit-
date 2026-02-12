import os
import discord
from discord.ext import commands
from datetime import datetime

# ───────────── ID CANALI ─────────────
ID_CANALE_COMANDI_UNICO = 1290648202961490010

ID_LOG_ORGANIZZAZIONI = 1424407810975858719
ID_LOG_ASSALTI = 1429160413542617118
ID_LOG_CORROTTI = 1425518868973228072

# ───────────── INTENTS ─────────────
intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# ───────────── VIEW APPROVA / RIFIUTA ─────────────
class ApprovaView(discord.ui.View):
    def __init__(self, richiedente: discord.User, tipo: str):
        super().__init__(timeout=None)
        self.richiedente = richiedente
        self.tipo = tipo

    @discord.ui.button(label="Accetta", style=discord.ButtonStyle.success)
    async def accetta(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = interaction.message.embeds[0]
        embed.color = discord.Color.green()
        embed.add_field(name="Stato", value=f"Accettata da {interaction.user}", inline=False)

        await interaction.message.edit(embed=embed, view=None)

        dm_embed = discord.Embed(
            title="Richiesta Accettata",
            description=f"La tua richiesta di **{self.tipo}** è stata accettata.",
            color=discord.Color.green()
        )

        try:
            await self.richiedente.send(embed=dm_embed)
        except:
            pass

        await interaction.response.send_message("Approvata.", ephemeral=True)

    @discord.ui.button(label="Rifiuta", style=discord.ButtonStyle.danger)
    async def rifiuta(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = interaction.message.embeds[0]
        embed.color = discord.Color.red()
        embed.add_field(name="Stato", value=f"Rifiutata da {interaction.user}", inline=False)

        await interaction.message.edit(embed=embed, view=None)
        await interaction.response.send_message("Rifiutata.", ephemeral=True)

# ───────────── MODAL CORROTTI ─────────────
class ModuloCorrotti(discord.ui.Modal, title="Richiesta Corruzione"):
    nome_roblox = discord.ui.TextInput(label="Nome Roblox")
    nome_discord = discord.ui.TextInput(label="Nome Discord")
    istituzione = discord.ui.TextInput(label="Istituzione")
    organizzazione = discord.ui.TextInput(label="Organizzazione")
    firma = discord.ui.TextInput(label="Firma")

    async def on_submit(self, interaction: discord.Interaction):
        embed = discord.Embed(
            title="Nuova Richiesta Corruzione",
            color=discord.Color.from_rgb(0, 0, 0),
            timestamp=datetime.utcnow()
        )
        embed.add_field(name="Roblox", value=self.nome_roblox.value, inline=True)
        embed.add_field(name="Discord", value=self.nome_discord.value, inline=True)
        embed.add_field(name="Istituzione", value=self.istituzione.value, inline=True)
        embed.add_field(name="Organizzazione", value=self.organizzazione.value, inline=True)
        embed.add_field(name="Firma", value=self.firma.value, inline=True)

        view = ApprovaView(interaction.user, "Corruzione")
        canale = interaction.client.get_channel(ID_LOG_CORROTTI)
        await canale.send(embed=embed, view=view)
        await interaction.response.send_message("Modulo inviato.", ephemeral=True)

# ───────────── MODAL ORGANIZZAZIONI ─────────────
class ModuloOrganizzazione(discord.ui.Modal, title="Registrazione Organizzazione"):
    nome_roblox = discord.ui.TextInput(label="Nome Roblox")
    nome_discord = discord.ui.TextInput(label="Nome Discord")
    nome_org = discord.ui.TextInput(label="Nome Organizzazione")
    tipo = discord.ui.TextInput(label="Tipo")
    membri = discord.ui.TextInput(label="Membri")

    async def on_submit(self, interaction: discord.Interaction):
        embed = discord.Embed(
            title="Nuova Organizzazione",
            color=discord.Color.from_rgb(0, 0, 0),
            timestamp=datetime.utcnow()
        )
        embed.add_field(name="Roblox", value=self.nome_roblox.value, inline=True)
        embed.add_field(name="Discord", value=self.nome_discord.value, inline=True)
        embed.add_field(name="Org", value=self.nome_org.value, inline=True)
        embed.add_field(name="Tipo", value=self.tipo.value, inline=True)
        embed.add_field(name="Membri", value=self.membri.value, inline=True)

        view = ApprovaView(interaction.user, "Organizzazione")
        canale = interaction.client.get_channel(ID_LOG_ORGANIZZAZIONI)
        await canale.send(embed=embed, view=view)
        await interaction.response.send_message("Registrazione inviata.", ephemeral=True)

# ───────────── MODAL ASSALTI ─────────────
class ModuloAssalti(discord.ui.Modal, title="Registro Assalto"):
    nome_roblox = discord.ui.TextInput(label="Nome Roblox")
    organizzazione = discord.ui.TextInput(label="Organizzazione")
    prove = discord.ui.TextInput(label="Prove Multimediali", style=discord.TextStyle.paragraph)
    motivazione = discord.ui.TextInput(label="Motivazione", style=discord.TextStyle.paragraph)

    async def on_submit(self, interaction: discord.Interaction):
        embed = discord.Embed(
            title="Nuovo Assalto",
            color=discord.Color.from_rgb(0, 0, 0),
            timestamp=datetime.utcnow()
        )
        embed.add_field(name="Roblox", value=self.nome_roblox.value, inline=True)
        embed.add_field(name="Organizzazione", value=self.organizzazione.value, inline=True)
        embed.add_field(name="Prove", value=self.prove.value, inline=True)
        embed.add_field(name="Motivazione", value=self.motivazione.value, inline=True)

        view = ApprovaView(interaction.user, "Assalto")
        canale = interaction.client.get_channel(ID_LOG_ASSALTI)
        await canale.send(embed=embed, view=view)
        await interaction.response.send_message("Assalto registrato.", ephemeral=True)

# ───────────── SLASH COMMANDS ─────────────
@bot.tree.command(name="registra-corrotti", description="Modulo corrotti")
async def registra_corrotti(interaction: discord.Interaction):
    if interaction.channel.id != ID_CANALE_COMANDI_UNICO:
        return await interaction.response.send_message(f"Puoi usare questo comando solo in <#{ID_CANALE_COMANDI_UNICO}>.", ephemeral=True)
    await interaction.response.send_modal(ModuloCorrotti())

@bot.tree.command(name="registra-organizzazione", description="Modulo organizzazione")
async def registra_organizzazione(interaction: discord.Interaction):
    if interaction.channel.id != ID_CANALE_COMANDI_UNICO:
        return await interaction.response.send_message(f"Puoi usare questo comando solo in <#{ID_CANALE_COMANDI_UNICO}>.", ephemeral=True)
    await interaction.response.send_modal(ModuloOrganizzazione())

@bot.tree.command(name="registro-assalti", description="Registro assalti")
async def registro_assalti(interaction: discord.Interaction):
    if interaction.channel.id != ID_CANALE_COMANDI_UNICO:
        return await interaction.response.send_message(f"Puoi usare questo comando solo in <#{ID_CANALE_COMANDI_UNICO}>.", ephemeral=True)
    await interaction.response.send_modal(ModuloAssalti())

# ───────────── READY ─────────────
@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Bot online come {bot.user}")

bot.run(os.environ.get('TOKEN'))