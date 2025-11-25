import streamlit as st
import urllib.parse

# 页面基础设置
st.set_page_config(page_title="文献真伪核对工具", layout="wide")

st.title("📚 文献真实性核对助手 (中文修正版)")
st.markdown("---")

# --- 侧边栏：输入 ---
with st.sidebar:
    st.header("1. 输入文献信息")
    
    # 接收用户输入
    raw_text = st.text_area(
        "请粘贴文献标题（每行一篇）：", 
        height=300, 
        placeholder="例如：\n深度学习在医学影像中的应用\nAttention is all you need\n..."
    )
    
    # 按钮
    check_btn = st.button("生成核对链接", type="primary")

# --- 主区域：显示结果 ---
if check_btn and raw_text:
    # 处理输入文字，按行分割，并去掉空行
    titles = [t.strip() for t in raw_text.split('\n') if t.strip()]
    
    if len(titles) == 0:
        st.warning("⚠️ 请输入有效的标题内容。")
    else:
        st.success(f"已识别 {len(titles)} 篇文献，请点击下方链接进行核实：")
        st.markdown("---")
        
        # 遍历每一篇文献生成链接
        for idx, title in enumerate(titles):
            # URL编码
            q = urllib.parse.quote(title)
            
            # --- 🔗 链接生成区域 (已修正知网链接) ---
            # 知网 (KNS8 总库搜索)
            cnki_url = f"https://kns.cnki.net/kns8/defaultresult/index?kw={q}"
            # 万方
            wanfang_url = f"https://s.wanfangdata.com.cn/paper?q={q}"
            # 谷歌学术
            google_url = f"https://scholar.google.com/scholar?q={q}"
            
            # 使用容器布局
            with st.container():
                st.subheader(f"{idx+1}. {title}")
                
                # 一行放三个按钮
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.markdown(f"👉 **[知网搜索 (中文版)]({cnki_url})**")
                with col2:
                    st.markdown(f"👉 **[万方数据]({wanfang_url})**")
                with col3:
                    st.markdown(f"👉 **[谷歌学术]({google_url})**")
                
                st.markdown("---") # 分割线

elif check_btn and not raw_text:
    st.error("请输入内容后再点击按钮。")

else:
    st.info("👈 请在左侧侧边栏输入文献标题，点击按钮开始。")
