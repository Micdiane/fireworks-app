import streamlit as st
from streamlit.components.v1 import html
import json
import time
import random

# 设置页面配置
st.set_page_config(
    page_title="跨地区烟花联欢",
    page_icon="🎆",
    layout="wide"
)

# 应用标题
st.title("🎆 跨地区实时烟花联欢 🎆")
st.subheader("与远方朋友一起放烟花，共度美好时光！")

# 用户输入区域
col1, col2 = st.columns(2)

with col1:
    user_name = st.text_input("您的昵称", value="游客")
    region = st.text_input("您所在地区", value="北京")

with col2:
    message = st.text_input("烟花显示的文字", value="新年快乐！")

# 烟花控制按钮
if st.button("🎆 发射烟花", key="firework_btn", type="primary"):
    if not user_name.strip():
        st.error("请输入您的昵称！")
    elif not message.strip():
        st.error("请输入要显示的文字！")
    else:
        st.session_state.fireworks = st.session_state.get('fireworks', [])
        # 添加新的烟花数据
        st.session_state.fireworks.append({
            'x': random.randint(100, 700),
            'y': random.randint(100, 400),
            'color': f"#{random.randint(0, 0xFFFFFF):06x}",
            'text': message,
            'user': user_name,
            'region': region,
            'timestamp': time.time()
        })

# 显示烟花区域
st.markdown("### 🎆 烟花展示区")

# 烟花效果的HTML代码
firework_html = f"""
<!DOCTYPE html>
<html>
<head>
    <style>
        #firework-container {{
            position: relative;
            width: 100%;
            height: 500px;
            background: linear-gradient(to bottom, #0c1445, #1a237e, #4a148c);
            border-radius: 10px;
            overflow: hidden;
        }}
        
        .firework {{
            position: absolute;
            width: 4px;
            height: 4px;
            border-radius: 50%;
            pointer-events: none;
        }}
        
        .particle {{
            position: absolute;
            width: 3px;
            height: 3px;
            border-radius: 50%;
            pointer-events: none;
        }}
        
        .text-display {{
            position: absolute;
            color: white;
            font-size: 20px;
            font-weight: bold;
            text-shadow: 0 0 10px rgba(255,255,255,0.8);
            pointer-events: none;
            animation: fadeInOut 2s ease-out;
        }}
        
        @keyframes fadeInOut {{
            0% {{ opacity: 0; transform: scale(0.5); }}
            50% {{ opacity: 1; transform: scale(1.2); }}
            100% {{ opacity: 0; transform: scale(1.5); }}
        }}
        
        .user-info {{
            position: absolute;
            color: #FFD700;
            font-size: 14px;
            text-shadow: 0 0 5px rgba(255,215,0,0.8);
            pointer-events: none;
        }}
        
        .instructions {{
            color: white;
            text-align: center;
            margin-top: 20px;
            font-size: 16px;
        }}
    </style>
</head>
<body>
    <div id="firework-container"></div>
    <div class="instructions">点击上方按钮发射烟花，与远方朋友一起庆祝！</div>

    <script>
        const container = document.getElementById('firework-container');
        const fireworks = {json.dumps(st.session_state.get('fireworks', []))};
        
        // 创建烟花效果
        function createFirework(fireworkData) {{
            const {x, y, color, text, user, region} = fireworkData;
            
            // 创建烟花上升效果
            const firework = document.createElement('div');
            firework.className = 'firework';
            firework.style.left = x + 'px';
            firework.style.top = container.clientHeight + 'px'; // 从底部开始
            firework.style.backgroundColor = color;
            firework.style.boxShadow = `0 0 10px ${color}`;
            
            container.appendChild(firework);
            
            // 烟花上升动画
            let currentY = container.clientHeight;
            const riseInterval = setInterval(() => {{
                currentY -= 5;
                firework.style.top = currentY + 'px';
                
                if (currentY <= y) {{
                    clearInterval(riseInterval);
                    container.removeChild(firework);
                    createExplosion(x, y, color, text, user, region);
                }}
            }}, 16);
        }}
        
        // 创建爆炸效果
        function createExplosion(x, y, color, text, user, region) {{
            // 创建文字显示
            const textDisplay = document.createElement('div');
            textDisplay.className = 'text-display';
            textDisplay.style.left = (x - text.length * 10) + 'px';
            textDisplay.style.top = (y - 20) + 'px';
            textDisplay.textContent = text;
            container.appendChild(textDisplay);
            
            // 创建用户信息显示
            const userInfo = document.createElement('div');
            userInfo.className = 'user-info';
            userInfo.style.left = (x - user.length * 7) + 'px';
            userInfo.style.top = (y + 15) + 'px';
            userInfo.textContent = `${{user}} ({{region}})`;
            container.appendChild(userInfo);
            
            // 创建爆炸粒子
            const particleCount = 100;
            for (let i = 0; i < particleCount; i++) {{
                const particle = document.createElement('div');
                particle.className = 'particle';
                particle.style.left = x + 'px';
                particle.style.top = y + 'px';
                particle.style.backgroundColor = color;
                particle.style.boxShadow = `0 0 5px ${color}`;
                
                container.appendChild(particle);
                
                // 随机方向和速度
                const angle = Math.random() * Math.PI * 2;
                const speed = 2 + Math.random() * 3;
                const vx = Math.cos(angle) * speed;
                const vy = Math.sin(angle) * speed;
                
                let px = x;
                let py = y;
                let opacity = 1;
                
                const particleInterval = setInterval(() => {{
                    px += vx;
                    py += vy;
                    opacity -= 0.01;
                    
                    particle.style.left = px + 'px';
                    particle.style.top = py + 'px';
                    particle.style.opacity = opacity;
                    
                    if (opacity <= 0) {{
                        clearInterval(particleInterval);
                        if (particle.parentNode) {{
                            container.removeChild(particle);
                        }}
                    }}
                }}, 16);
            }}
            
            // 移除文字和用户信息
            setTimeout(() => {{
                if (textDisplay.parentNode) {{
                    container.removeChild(textDisplay);
                }}
                if (userInfo.parentNode) {{
                    container.removeChild(userInfo);
                }}
            }}, 2000);
        }}
        
        // 执行所有烟花效果
        fireworks.forEach(fw => {{
            setTimeout(() => {{
                createFirework(fw);
            }}, Math.random() * 1000); // 随机延迟，避免同时爆炸
        }});
        
        // 模拟远程烟花（随机生成）
        setInterval(() => {{
            if (Math.random() > 0.8) {{ // 20% 概率生成远程烟花
                const remoteFirework = {{
                    x: Math.random() * (container.clientWidth - 100) + 50,
                    y: Math.random() * 300 + 50,
                    color: `#${{Math.floor(Math.random()*16777215).toString(16).padStart(6, '0')}}`,
                    text: ['新年快乐', '万事如意', '恭喜发财', '身体健康'][Math.floor(Math.random() * 4)],
                    user: ['上海朋友', '广州朋友', '深圳朋友', '杭州朋友'][Math.floor(Math.random() * 4)],
                    region: ['上海', '广州', '深圳', '杭州'][Math.floor(Math.random() * 4)]
                }};
                createFirework(remoteFirework);
            }}
        }}, 3000);
    </script>
</body>
</html>
"""

# 渲染烟花HTML
html(firework_html, height=600)

# 显示烟花历史
if 'fireworks' in st.session_state and st.session_state.fireworks:
    st.subheader("📝 烟花发射历史")
    for i, fw in enumerate(st.session_state.fireworks[-10:], 1):  # 只显示最近10个
        st.write(f"{i}. {fw['user']} ({fw['region']}) 发射了烟花，显示文字: '{fw['text']}'")

# 添加一些说明
st.markdown("---")
st.info("💡 提示：在真实部署环境中，您可以连接WebSocket服务器实现真正的跨地区实时联机效果。当前版本为演示版本，模拟了远程烟花效果。")
