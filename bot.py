import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

# 1. Mở két sắt .env và lấy Token
load_dotenv()
TOKEN = os.getenv('discord_token')

if not TOKEN:
    raise ValueError("Lỗi: Không tìm thấy DISCORD_TOKEN trong file .env. Hãy kiểm tra lại!")

# 2. Thiết lập Quyền hạn (Intents)
intents = discord.Intents.default()
intents.message_content = True # Cho phép bot đọc được nội dung tin nhắn

# 3. Khởi tạo Bot với tiền tố lệnh (prefix)
# Dù sau này bot tự động gửi lịch, nhưng ta vẫn nên có tiền tố để test thủ công
bot = commands.Bot(command_prefix='k!', intents=intents)

# 4. Sự kiện khi Bot online thành công
@bot.event
async def on_ready():
    print("="*40)
    print(f'✅ Đăng nhập thành công với tên: {bot.user.name}')
    print(f'🆔 ID của Bot: {bot.user.id}')
    print("="*40)
    
    # Tại đây, trong tương lai chúng ta sẽ kích hoạt scheduler.py
    # Ví dụ: scheduler.start_jobs(bot)

# 5. Một lệnh cơ bản để test bot có phản hồi không
@bot.command(name='ping')
async def ping(ctx):
    """Lệnh test kết nối của bot"""
    await ctx.send('Pong! 🏓 Hệ thống hoạt động bình thường.')

# 6. Kích hoạt Bot
if __name__ == "__main__":
    bot.run(TOKEN)