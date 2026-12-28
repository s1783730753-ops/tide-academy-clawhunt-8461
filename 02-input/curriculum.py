# Original fictional curriculum. Each row: term, translation, explanation, translation.
import json
from pathlib import Path
raw = [
("layout","design","视觉层级","Visual hierarchy","用对比与留白组织界面","Use contrast and space to guide attention",[
("对比","Contrast","使用明度、大小和字重突出最重要的操作，避免所有元素喊得一样响。","Use luminance, scale and weight to emphasize the primary action; not everything should shout."),
("对齐","Alignment","把相关内容对齐到共同基线，让读者不必寻找阅读起点。","Align related content to a shared baseline so readers can predict where to look."),
("邻近","Proximity","把有关内容放在一起，将不相关的内容用更大的间距分开。","Group related content and separate unrelated groups with larger gaps."),
("留白","Whitespace","留出空间帮助阅读和分组，空白不是需要填满的缺陷。","Use open space to support grouping and reading; empty space is not a defect.")]),
("color","design","色彩系统","Color systems","建立可访问的语义色板","Build an accessible semantic palette",[
("语义色","Semantic color","按角色定义颜色，例如成功、警告和主操作，便于一致复用。","Name colors by role such as success, warning and primary action for consistent reuse."),
("对比度","Contrast ratio","普通文字和背景的对比度至少应为4.5:1，不能只凭主观感受。","Aim for at least 4.5:1 text-to-background contrast for ordinary text; measure it."),
("非色彩信号","Non-color cue","错误状态还应有文字或图标，不应仅以红色传递含义。","Accompany error colors with text or icons instead of relying on hue alone."),
("色板令牌","Palette tokens","将重复使用的颜色抽象为可复用变量，降低主题调整成本。","Abstract recurring hues into reusable variables to simplify theme adjustments.")]),
("type","design","排版与阅读","Typography and reading","打造易扫描的文字层级","Create readable and scannable text hierarchies",[
("字号层级","Type scale","用少量固定级别区别标题、正文和辅助信息。","Use a small consistent hierarchy for headings, body text and secondary information."),
("行高","Line height","增大正文行间距离可以减少拥挤，但过大间距会破坏段落联系。","Sufficient line spacing reduces crowding; excessive spacing breaks paragraph cohesion."),
("行宽","Line measure","限制每行长度，让眼睛更容易从行尾回到下一行开头。","Limit line length to make the return sweep from one line to the next easier."),
("字重","Font weight","用有限的字重表示强调，不要给每一个词都加粗。","Use a limited set of weights for emphasis instead of bolding every word.")]),
("ux","design","交互设计","Interaction design","让状态、错误和反馈清晰可预测","Make states, errors and feedback predictable",[
("反馈","Feedback","操作后及时确认结果，例如保存成功或失败提示。","Confirm an action promptly, with success or failure feedback."),
("错误恢复","Error recovery","提供可以修正的提示，保留已填写的数据。","Offer a corrective hint and preserve previously entered data."),
("键盘焦点","Keyboard focus","为交互元素提供可见焦点指示和合理的顺序。","Provide visible focus indicators and a logical tab sequence."),
("空状态","Empty state","解释为什么没有内容并提供清除过滤或创建内容的下一步。","Explain why no content is visible and offer a next action.")]),
("data","data","数据素养","Data literacy","从数据定义到可核查结论","From data definitions to verifiable conclusions",[
("单位","Units","比较之前确认单位、时间段和口径一致。","Check units, time periods and definitions before comparing."),
("缺失值","Missing values","缺失不等于零；在汇总前记录处理规则。","Missing is not zero; document your handling rule before aggregation."),
("中位数","Median","排序后的中间值对极端值比平均数更稳健。","The middle value of a sorted sample is less sensitive to outliers than the mean."),
("分母","Denominator","百分比必须明确分母，避免以不同人群的比例直接比较。","State the denominator of percentages; do not silently compare different populations.")]),
("charts","data","图表表达","Chart communication","选择合适图形并避免误导","Choose appropriate charts and avoid misleading displays",[
("条形图","Bar chart","使用共同比较基线表达类别大小。","Use a common baseline to compare categorical magnitudes."),
("折线图","Line chart","有序时间数据适合用折线表达趋势，不随意连接类别。","Use lines for ordered time trends, not arbitrary categories."),
("零基线","Zero baseline","表示长度的条形图应从零开始，以免夸大差异。","Length-encoded bars should start at zero to avoid exaggerating differences."),
("直接标注","Direct labeling","直接标注关键数值可减轻在图例与图形间往返的负担。","Directly label key values to reduce repeated legend lookups.")]),
("metrics","data","指标设计","Metric design","把目标转化为可靠指标","Turn goals into trustworthy metrics",[
("目标","Goal","先定义期望的变化，再挑选能够反映它的指标。","Define the desired change before selecting the metric that reflects it."),
("口径","Definition","写清测量对象、事件和时间窗口，确保复算一致。","Specify the entity, event and time window for consistent recalculation."),
("领先指标","Leading indicator","能提前反映进展的信号不能保证最终结果。","An early signal of progress does not guarantee the final outcome."),
("护栏指标","Guardrail metric","监测副作用，防止只优化主指标而损害体验。","Monitor side effects so improving a primary metric does not harm experience.")]),
("experiment","data","实验入门","Experiment fundamentals","设计可解释的比较","Design interpretable comparisons",[
("假设","Hypothesis","在看结果之前说明预期影响及其可检验方式。","State the expected effect and a testable prediction before seeing results."),
("对照组","Control group","保留基线条件，用于区分干预效果和自然变化。","Maintain baseline conditions to separate intervention effects from natural variation."),
("随机分配","Random assignment","随机划分组别可减少系统性分组偏差。","Random assignment reduces systematic differences between groups."),
("样本量","Sample size","样本过少时不确定性大，不能把短期波动当成结论。","Small samples have high uncertainty; short-term fluctuations are not firm conclusions.")]),
("plan","practice","项目规划","Project planning","从目标到可执行的里程碑","Turn goals into actionable milestones",[
("范围","Scope","明确交付物与不包含的事项，减少需求误解。","State deliverables and exclusions to reduce misunderstanding."),
("里程碑","Milestone","按可验证结果拆分工作，而不仅记录忙碌时间。","Split work into verifiable outcomes instead of time spent."),
("依赖","Dependency","识别需要其他步骤先完成的工作，避免阻塞。","Identify prerequisites to avoid blocked tasks."),
("缓冲","Buffer","为不确定工作留有余量，并定期更新估计。","Reserve time for uncertain work and update estimates regularly.")]),
("notes","practice","有效笔记","Effective notes","把信息变成可回顾的知识","Turn information into reviewable knowledge",[
("提取","Extraction","记录关键观点，而不是逐字抄写所有内容。","Extract key ideas instead of transcribing every word."),
("关联","Connection","把新观点连到已有知识，提高回忆线索。","Relate new ideas to prior knowledge to improve retrieval cues."),
("回忆","Retrieval","合上笔记，用自己的话回忆并检查遗漏。","Close the notes, recall in your own words and check gaps."),
("间隔","Spacing","在多个日期安排复习，比一次集中重复更有价值。","Review across multiple days instead of relying on one massed repetition.")]),
("research","practice","用户研究","User research","以证据理解使用需求","Understand needs through evidence",[
("研究问题","Research question","先明确要知道什么，而非提前寻找支持想法的答案。","Define what you need to learn rather than seeking support for a predetermined idea."),
("中立提问","Neutral prompt","避免引导性措辞，请受访者描述实际行为。","Avoid leading phrasing; ask participants about actual behavior."),
("主题归纳","Thematic grouping","把观察按重复主题归类，同时保留原始证据。","Group observations into recurring themes while retaining source evidence."),
("限制","Limitations","记录样本代表性及不确定因素，不夸大结论。","State sample representativeness and uncertainties; do not overclaim.")]),
("qa","practice","质量复核","Quality review","用明确标准减少交付漏洞","Prevent delivery gaps with clear checks",[
("验收标准","Acceptance criterion","将需求写为可观察、可判定的条件。","Express a requirement as an observable, decidable condition."),
("边界测试","Boundary test","检查空值、极限、重复操作及失败状态。","Check empty values, limits, repeated actions and failure states."),
("干净环境","Clean environment","从新副本按说明启动，发现隐藏依赖。","Start from a fresh copy following the instructions to expose hidden dependencies."),
("证据","Evidence","记录实际执行命令、版本和结果，不能把预期当成实测。","Record real commands, versions and outcomes; expected results are not test evidence.")])
]
courses=[]
for i,(cid,cat,zh,en,desc_zh,desc_en,lessons) in enumerate(raw):
    loc=lambda a,b: {"zh":a,"en":b}
    ls=[{"id":f"{cid}-{j+1}","title":loc(a,b),"content":loc(c,d),"minutes":6+j*2} for j,(a,b,c,d) in enumerate(lessons)]
    qs=[]
    for j,l in enumerate(ls):
        opts=[{"label":v["title"],"correct":v["id"]==l["id"]} for v in ls]
        # deterministic rotate correct position to prevent repeated patterns
        shift=(j+i+1)%4;opts=opts[shift:]+opts[:shift]
        qs.append({"prompt":loc("下列说明对应哪个概念？ "+l["content"]["zh"],"Which concept matches this description? "+l["content"]["en"]),"options":opts})
    # Synthesis is not identical to a fact prompt: choice asks for complete set.
    opts=[]
    comb=[(0,1,2,3),(0,1,1,3),(0,2,2,3),(1,2,3,3)]
    for j,idx in enumerate(comb):
        opts.append({"label":loc("、".join(ls[k]["title"]["zh"] for k in idx),", ".join(ls[k]["title"]["en"] for k in idx)),"correct":j==0})
    shift=(i+2)%4;opts=opts[shift:]+opts[:shift]
    qs.append({"prompt":loc("哪项完整包含本课程的四个不同核心概念？","Which option includes all four distinct core concepts from this course?"),"options":opts})
    courses.append({"id":cid,"category":cat,"title":loc(zh,en),"description":loc(desc_zh,desc_en),"level": ["foundation","intermediate","advanced"][i%3],"lessons":ls,"quiz":qs})
p=Path(__file__).parent/"courses.json"
p.write_text(json.dumps(courses,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
