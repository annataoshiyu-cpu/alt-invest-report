from groq import Groq
import smtplib
from email.mime.text import MIMEText
from datetime import datetime
import os

date_str = datetime.now().strftime("%Y年%m月%d日")

client = Groq(api_key=os.environ["GROQ_API_KEY"])

prompt = f"""你是一名专注于另类投资市场资讯的专业投资者。请整理截至{date_str}的最新另类投资市场动态双周报，重点覆盖过去一周内的重大事件。输出使用中文。

【时效性要求】
- 只纳入2025年或2026年发布的新闻或公告
- 行业趋势类数据必须注明数据来源年份
- 2024年及以前的统计数据不得作为"最新动态"单独列条

【覆盖范围（六大板块）】
1. Private Equity（≥5亿美元交易；重点GP：Blackstone/KKR/Apollo/Carlyle/EQT/CVC/Silver Lake/TPG/Brookfield/General Atlantic/Warburg Pincus/Hillhouse/PAG/Goldman Sachs）
2. Private Credit（Ares/Apollo/Blackstone Credit/Oaktree/HPS/Sixth Street）
3. Real Assets基建地产（数据中心/能源转型/交通基建优先）
4. Hedge Fund（AUM变化≥10亿美元；Macro/Quant/L-S Equity/Event-Driven）
5. Co-investment
6. VC行业趋势（≥1亿美元融资；AI/生物科技/气候科技/企业软件）

【每条信息必须包含以下字段】
- 标的公司简介：主营业务、所处行业、商业模式（上市公司注明交易所及代码）
- 当前估值/市值：具体数字及参照基准；有历史收购价则对比列出
- 估值倍数：EV/EBITDA、EV/Revenue、P/E等；无数据注明"暂无公开倍数数据"
- 摘要：不少于2句，含事件背景+核心数据+交易结构
- 关键数据：交易规模/估值/募资金额
- 解读：不少于2句，说明行业意义
- 来源：媒体名称（如Bloomberg/Reuters/FT/WSJ/PEI等）

【输出格式】
【另类投资市场动态双周报】— {date_str}
━━━━━━━━━━━━━━━━━
📌 一、Private Equity
━━━━━━━━━━━━━━━━━
（每条含以上所有字段，每板块3-5条，无新动态注明"本期无重大动态"）

━━━━━━━━━━━━━━━━━
📌 二、Private Credit
━━━━━━━━━━━━━━━━━

━━━━━━━━━━━━━━━━━
📌 三、Real Assets
━━━━━━━━━━━━━━━━━

━━━━━━━━━━━━━━━━━
📌 四、Hedge Fund
━━━━━━━━━━━━━━━━━

━━━━━━━━━━━━━━━━━
📌 五、Co-investment
━━━━━━━━━━━━━━━━━

━━━━━━━━━━━━━━━━━
📌 六、VC 行业趋势
━━━━━━━━━━━━━━━━━

━━━━━━━━━━━━━━━━━
💡 本期要点小结
━━━━━━━━━━━━━━━━━
（3-4句总结本期2-3个最值得关注的信号或趋势）

【语气要求】客观中立，不使用推荐性措辞，不确定信息标注"来源待核实"。

【重要】所有公司名、基金名、人名必须使用真实全称，严禁用[Company]、[Firm]、[Fund]、[某公司]等占位符替代。这是专业金融报告，读者需要看到真实的机构名称。"""

print("正在生成报告...")
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "user", "content": prompt}],
    max_tokens=4096
)
report = response.choices[0].message.content
print("报告生成完成，正在发送邮件...")

msg = MIMEText(report, "plain", "utf-8")
msg["Subject"] = f"【另类投资市场动态双周报】— {date_str}"
msg["From"] = "annataoshiyu@gmail.com"
msg["To"] = "annataoshiyu@gmail.com"

with smtplib.SMTP("smtp.gmail.com", 587) as s:
    s.ehlo()
    s.starttls()
    s.login("annataoshiyu@gmail.com", os.environ["GMAIL_PASSWORD"])
    s.send_message(msg)
    print("发送成功！")
