import discord
from discord.ext import commands
import subprocess
import os

TOKEN = "YOUR_BOT_TOKEN"

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# --- Helper to run FFmpeg ---
def run_ffmpeg(input_file, output_file, ffmpeg_args):
    command = ["ffmpeg", "-y", "-i", input_file, *ffmpeg_args, output_file]
    subprocess.run(command, check=True)

# --- Event when bot is ready ---
@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

# --- HUE COMMAND ---
@bot.command()
async def hue(ctx, angle: int):
    if not (0 <= angle <= 360):
        await ctx.send("Hue must be 0-360")
        return

    input_file = "input.mp4"  # Replace with uploaded file logic
    output_file = f"output_hue_{angle}.mp4"
    run_ffmpeg(input_file, output_file, ["-vf", f"hue=h={angle}"])
    await ctx.send(file=discord.File(output_file))

# --- PITCH COMMAND ---
@bot.command()
async def pitch(ctx, semitones: float):
    if not (-12 <= semitones <= 12):
        await ctx.send("Pitch must be -12 to 12 semitones")
        return

    input_file = "input.mp4"
    output_file = f"output_pitch_{semitones}.mp4"
    factor = 2 ** (semitones / 12)
    run_ffmpeg(input_file, output_file, ["-af", f"asetrate=44100*{factor},aresample=44100"])
    await ctx.send(file=discord.File(output_file))

# --- NEGATE ---
@bot.command()
async def negate(ctx):
    input_file = "input.mp4"
    output_file = "output_negate.mp4"
    run_ffmpeg(input_file, output_file, ["-vf", "negate"])
    await ctx.send(file=discord.File(output_file))

# --- HFLIP / VFLIP ---
@bot.command()
async def hflip(ctx):
    run_ffmpeg("input.mp4", "output_hflip.mp4", ["-vf", "hflip"])
    await ctx.send(file=discord.File("output_hflip.mp4"))

@bot.command()
async def vflip(ctx):
    run_ffmpeg("input.mp4", "output_vflip.mp4", ["-vf", "vflip"])
    await ctx.send(file=discord.File("output_vflip.mp4"))

# --- SWIRL ---
@bot.command()
async def swirl(ctx, amount: int):
    if not (-360 <= amount <= 360):
        await ctx.send("Swirl amount must be -360 to 360")
        return
    run_ffmpeg("input.mp4", "output_swirl.mp4", ["-vf", f"swirl=angle={amount}"])
    await ctx.send(file=discord.File("output_swirl.mp4"))

# --- ADD TEXT / CAPTION ---
@bot.command()
async def caption(ctx, *, text: str):
    run_ffmpeg("input.mp4", "output_caption.mp4", ["-vf", f"drawtext=text='{text}':x=(w-text_w)/2:y=(h-text_h)/2:fontsize=40:fontcolor=white"])
    await ctx.send(file=discord.File("output_caption.mp4"))

# --- CONCAT EXAMPLE ---
@bot.command()
async def concat(ctx, start: int, end: int):
    # Example for concat 1 to 2 files
    with open("concat_list.txt", "w") as f:
        for i in range(start, end+1):
            f.write(f"file 'input{i}.mp4'\n")
    run_ffmpeg("concat_list.txt", "output_concat.mp4", ["-f", "concat", "-safe", "0", "-c", "copy"])
    await ctx.send(file=discord.File("output_concat.mp4"))

# --- Placeholder for magik/gmagik/blend ---
@bot.command()
async def magik(ctx):
    await ctx.send("Magik effect applied (placeholder)")

@bot.command()
async def gmagik(ctx):
    await ctx.send("Gmagik effect applied (placeholder)")

@bot.command()
async def blend(ctx, layer1: str, layer2: str):
    await ctx.send(f"Blending {layer1} and {layer2} (placeholder)")

bot.run(TOKEN)
