from __future__ import annotations

import html
import zipfile
from pathlib import Path


OUT = Path("预备党员转正答辩PPT_模板.pptx")
W, H = 12192000, 6858000  # 16:9


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def emu(x: float) -> int:
    return int(x * 914400)


def color(hex_value: str) -> str:
    return hex_value.replace("#", "").upper()


def shape_rect(idx, name, x, y, w, h, fill="#FFFFFF", line="#FFFFFF", alpha=None):
    alpha_xml = f"<a:alpha val=\"{alpha}\"/>" if alpha else ""
    return f"""
    <p:sp>
      <p:nvSpPr><p:cNvPr id="{idx}" name="{esc(name)}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
      <p:spPr>
        <a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/><a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>
        <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
        <a:solidFill><a:srgbClr val="{color(fill)}">{alpha_xml}</a:srgbClr></a:solidFill>
        <a:ln><a:solidFill><a:srgbClr val="{color(line)}"/></a:solidFill></a:ln>
      </p:spPr>
      <p:txBody><a:bodyPr/><a:lstStyle/><a:p/></p:txBody>
    </p:sp>"""


sad

tuydrhtyh

def shape_round_rect(idx, name, x, y, w, h, fill="#FFFFFF", line="#DDDDDD"):
    return f"""
    <p:sp>
      <p:nvSpPr><p:cNvPr id="{idx}" name="{esc(name)}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
      <p:spPr>
        <a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/><a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>
        <a:prstGeom prst="roundRect"><a:avLst/></a:prstGeom>
        <a:solidFill><a:srgbClr val="{color(fill)}"/></a:solidFill>
        <a:ln w="12700"><a:solidFill><a:srgbClr val="{color(line)}"/></a:solidFill></a:ln>
      </p:spPr>
      <p:txBody><a:bodyPr/><a:lstStyle/><a:p/></p:txBody>
    </p:sp>"""


def shape_line(idx, name, x1, y1, x2, y2, line="#B21F24", width=2):
    return f"""
    <p:cxnSp>
      <p:nvCxnSpPr><p:cNvPr id="{idx}" name="{esc(name)}"/><p:cNvCxnSpPr/><p:nvPr/></p:nvCxnSpPr>
      <p:spPr>
        <a:xfrm><a:off x="{emu(x1)}" y="{emu(y1)}"/><a:ext cx="{emu(x2-x1)}" cy="{emu(y2-y1)}"/></a:xfrm>
        <a:prstGeom prst="line"><a:avLst/></a:prstGeom>
        <a:ln w="{int(width*12700)}"><a:solidFill><a:srgbClr val="{color(line)}"/></a:solidFill></a:ln>
      </p:spPr>
    </p:cxnSp>"""


def textbox(idx, name, x, y, w, h, text, size=24, bold=False, color_hex="#222222", align="l"):
    paras = []
    for line in text.split("\n"):
        paras.append(
            f"""<a:p><a:pPr algn="{align}"/><a:r><a:rPr lang="zh-CN" sz="{size*100}" b="{1 if bold else 0}">
            <a:solidFill><a:srgbClr val="{color(color_hex)}"/></a:solidFill>
            <a:latin typeface="Microsoft YaHei"/><a:ea typeface="Microsoft YaHei"/></a:rPr><a:t>{esc(line)}</a:t></a:r></a:p>"""
        )
    return f"""
    <p:sp>
      <p:nvSpPr><p:cNvPr id="{idx}" name="{esc(name)}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
      <p:spPr><a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/><a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>
      <a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/><a:ln><a:noFill/></a:ln></p:spPr>
      <p:txBody><a:bodyPr wrap="square" anchor="mid"/><a:lstStyle/>{''.join(paras)}</p:txBody>
    </p:sp>"""


def bullets(idx, name, x, y, w, h, items, size=20, color_hex="#333333"):
    paras = []
    for item in items:
        paras.append(
            f"""<a:p><a:pPr marL="228600" indent="-171450"><a:buChar char="·"/></a:pPr>
            <a:r><a:rPr lang="zh-CN" sz="{size*100}">
            <a:solidFill><a:srgbClr val="{color(color_hex)}"/></a:solidFill>
            <a:latin typeface="Microsoft YaHei"/><a:ea typeface="Microsoft YaHei"/></a:rPr><a:t>{esc(item)}</a:t></a:r></a:p>"""
        )
    return f"""
    <p:sp>
      <p:nvSpPr><p:cNvPr id="{idx}" name="{esc(name)}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
      <p:spPr><a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/><a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>
      <a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/><a:ln><a:noFill/></a:ln></p:spPr>
      <p:txBody><a:bodyPr wrap="square"/><a:lstStyle/>{''.join(paras)}</p:txBody>
    </p:sp>"""


def logo_placeholder(idx, label, x):
    return (
        shape_round_rect(idx, label, x, 0.35, 1.05, 1.05, "#FFF7F7", "#D8A0A3")
        + textbox(idx + 100, label + " text", x, 0.52, 1.05, 0.52, label, 15, True, "#A9141B", "ctr")
    )


def header(title):
    return (
        shape_rect(20, "top band", 0, 0, 13.333, 0.28, "#B21F24", "#B21F24")
        + textbox(21, "header title", 0.65, 0.48, 8.2, 0.55, title, 24, True, "#B21F24")
        + shape_line(22, "header line", 0.65, 1.1, 4.1, 1.1, "#D4A017", 3)
    )


def footer(note):
    return (
        shape_line(90, "footer line", 0.65, 6.82, 12.7, 6.82, "#E8D4D5", 1)
        + textbox(91, "footer note", 0.68, 6.45, 11.9, 0.35, note, 11, False, "#8A6F70")
    )


def image_box(idx, label, x, y, w, h):
    return (
        shape_round_rect(idx, label, x, y, w, h, "#F7F7F7", "#D7D7D7")
        + textbox(idx + 1, label + " text", x + 0.1, y + h / 2 - 0.18, w - 0.2, 0.36, label, 15, False, "#777777", "ctr")
    )


slides = []

slides.append(
    shape_rect(1, "background", 0, 0, 13.333, 7.5, "#FBF7F2", "#FBF7F2")
    + shape_rect(2, "red panel", 0, 0, 13.333, 2.1, "#B21F24", "#B21F24")
    + shape_rect(3, "gold bar", 0, 2.1, 13.333, 0.08, "#D4A017", "#D4A017")
    + logo_placeholder(4, "党徽", 0.78)
    + logo_placeholder(6, "校徽", 2.03)
    + logo_placeholder(8, "院徽", 3.28)
    + textbox(30, "title", 0.82, 2.85, 8.8, 1.15, "预备党员转正答辩", 44, True, "#B21F24")
    + textbox(31, "subtitle", 0.88, 4.1, 7.6, 0.55, "个人情况 · 学习教育 · 党员作用发挥", 22, False, "#5B393C")
    + textbox(32, "info", 0.9, 5.25, 6.6, 1.0, "汇报人：【姓名】\n所在党支部：【党支部名称】\n汇报时间：2026年5月【日】", 19, False, "#333333")
    + image_box(40, "个人正装照 / 支部活动图", 9.2, 2.75, 3.0, 3.35)
)

slides.append(
    shape_rect(1, "background", 0, 0, 13.333, 7.5, "#FFFFFF", "#FFFFFF")
    + header("目录")
    + textbox(30, "big", 0.86, 1.62, 4.2, 0.7, "四个部分", 32, True, "#B21F24")
    + textbox(31, "agenda", 1.08, 2.55, 10.8, 2.9, "01  个人情况介绍\n02  预备期间思想与学习教育情况\n03  支部组织生活参与情况\n04  党员作用发挥与转正表态", 27, True, "#333333")
    + footer("建议用时：20秒。答辩总时长控制在4-5分钟。")
)

slides.append(
    shape_rect(1, "background", 0, 0, 13.333, 7.5, "#FFFFFF", "#FFFFFF")
    + header("01 个人情况介绍")
    + image_box(30, "个人照片", 0.8, 1.55, 3.25, 4.45)
    + textbox(40, "name", 4.55, 1.55, 6.6, 0.7, "【姓名】", 34, True, "#B21F24")
    + bullets(41, "profile bullets", 4.65, 2.45, 7.0, 2.75, [
        "身份信息：【年级/专业/班级】",
        "预备党员接收时间：【2025年5月】",
        "培养联系人/入党介绍人：【姓名】",
        "主要任职与服务经历：【学生工作/志愿服务】",
    ], 21)
    + image_box(50, "荣誉证书 / 活动图", 8.85, 5.18, 2.9, 0.88)
    + footer("建议用时：40秒。突出基础信息和预备期成长主线。")
)

slides.append(
    shape_rect(1, "background", 0, 0, 13.333, 7.5, "#FFFFFF", "#FFFFFF")
    + header("02 思想动态与理论学习")
    + textbox(30, "lead", 0.82, 1.45, 11.2, 0.78, "坚持把理论学习同专业成长、日常实践结合起来", 28, True, "#333333")
    + image_box(40, "理论学习记录 / 笔记照片", 0.82, 2.45, 3.75, 2.45)
    + image_box(42, "主题党日 / 学习强国截图", 4.82, 2.45, 3.75, 2.45)
    + image_box(44, "时政学习心得关键词图", 8.82, 2.45, 3.15, 2.45)
    + bullets(50, "thoughts", 0.95, 5.28, 10.9, 0.85, [
        "围绕2026年1月至3月8日期间重点时政与支部学习内容，形成阶段性认识",
        "在学习中对照党员标准，查摆不足、明确努力方向",
    ], 18)
    + footer("建议用时：50秒。请把具体学习内容替换为本人真实经历。")
)

slides.append(
    shape_rect(1, "background", 0, 0, 13.333, 7.5, "#FFFFFF", "#FFFFFF")
    + header("03 学业与科研情况")
    + image_box(30, "课程学习 / 实验室 / 项目图", 0.82, 1.55, 4.2, 3.35)
    + textbox(40, "study title", 5.55, 1.65, 5.7, 0.55, "立足专业学习，提升服务本领", 28, True, "#B21F24")
    + bullets(41, "study bullets", 5.65, 2.55, 6.3, 2.2, [
        "课程学习：【成绩/核心课程/学习状态】",
        "科研训练：【课题方向/实验进展/论文竞赛】",
        "能力提升：【工具技能/团队协作/问题解决】",
    ], 21)
    + image_box(50, "成果截图 / 竞赛证书", 5.65, 5.05, 2.75, 0.9)
    + image_box(52, "论文/项目/报告截图", 8.65, 5.05, 2.95, 0.9)
    + footer("建议用时：50秒。研究生可加入导师课题组表现；本科生可加入课程/竞赛/实践。")
)

slides.append(
    shape_rect(1, "background", 0, 0, 13.333, 7.5, "#FFFFFF", "#FFFFFF")
    + header("04 支部组织生活参与情况")
    + image_box(30, "支部大会照片", 0.75, 1.55, 3.55, 2.35)
    + image_box(32, "主题党日照片", 4.9, 1.55, 3.55, 2.35)
    + image_box(34, "志愿服务/集体活动照片", 9.05, 1.55, 3.55, 2.35)
    + bullets(40, "org bullets", 1.0, 4.55, 10.7, 1.18, [
        "按时参加支部大会、主题党日、集中学习与组织生活",
        "主动完成支部安排任务，在集体活动中增强组织观念",
        "对照支部考察意见，持续改进学习、工作和生活作风",
    ], 20)
    + footer("建议用时：45秒。用2-3张真实支部活动照片，比大段文字更有说服力。")
)

slides.append(
    shape_rect(1, "background", 0, 0, 13.333, 7.5, "#FFFFFF", "#FFFFFF")
    + header("05 党员作用发挥")
    + textbox(30, "role lead", 0.82, 1.45, 11.5, 0.6, "在关键处站出来，在日常中看得见", 30, True, "#B21F24")
    + image_box(40, "服务同学 / 志愿服务", 0.9, 2.45, 3.3, 2.55)
    + image_box(42, "班级/科研团队协作", 5.0, 2.45, 3.3, 2.55)
    + image_box(44, "先锋模范具体事例", 9.1, 2.45, 3.3, 2.55)
    + bullets(50, "role bullets", 0.95, 5.4, 10.9, 0.72, [
        "结合本人岗位写具体事例：服务同学、科研攻关、志愿服务、班级建设等",
        "强调可验证的行动和结果，避免空泛表态",
    ], 18)
    + footer("建议用时：55秒。这页是重点，最好放一个最具体、最能体现党员标准的案例。")
)

slides.append(
    shape_rect(1, "background", 0, 0, 13.333, 7.5, "#FFFFFF", "#FFFFFF")
    + header("06 不足与改进方向")
    + textbox(30, "left title", 0.92, 1.55, 4.5, 0.55, "存在不足", 27, True, "#B21F24")
    + textbox(31, "right title", 7.0, 1.55, 4.5, 0.55, "下一步计划", 27, True, "#B21F24")
    + bullets(40, "weakness", 0.98, 2.4, 5.0, 2.3, [
        "理论学习的系统性仍需增强",
        "把专业能力转化为服务贡献还需更主动",
        "面对复杂任务时统筹效率有待提升",
    ], 21)
    + bullets(42, "plan", 7.05, 2.4, 5.0, 2.3, [
        "持续强化理论学习与支部实践",
        "围绕学业科研产出形成可量化目标",
        "在支部和集体中承担更多实际工作",
    ], 21)
    + shape_line(50, "divider", 6.55, 1.6, 6.55, 5.65, "#E8D4D5", 2)
    + footer("建议用时：40秒。语气真诚，改进方向写得具体一点。")
)

slides.append(
    shape_rect(1, "background", 0, 0, 13.333, 7.5, "#FFFFFF", "#FFFFFF")
    + header("07 转正表态")
    + textbox(30, "statement", 1.0, 1.75, 11.2, 2.25, "若党组织批准我按期转为中共正式党员，我将继续以党员标准严格要求自己，在理论学习、专业成长、服务同学和支部建设中发挥先锋模范作用。", 28, True, "#333333", "ctr")
    + image_box(40, "支部合影 / 个人学习工作照片", 3.2, 4.2, 6.9, 1.55)
    + footer("建议用时：35秒。可根据本人语气调整为更自然的表态。")
)

slides.append(
    shape_rect(1, "background", 0, 0, 13.333, 7.5, "#B21F24", "#B21F24")
    + shape_rect(2, "gold", 0, 6.75, 13.333, 0.1, "#D4A017", "#D4A017")
    + textbox(30, "thanks", 1.0, 2.65, 11.3, 0.95, "请各位老师、同志批评指正", 38, True, "#FFFFFF", "ctr")
    + textbox(31, "qa", 1.0, 3.75, 11.3, 0.45, "汇报完毕", 22, False, "#F8E7E7", "ctr")
)


def slide_xml(shapes: str) -> str:
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
       xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
       xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld><p:spTree>
    <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
    <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>
    {shapes}
  </p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sld>"""


CONTENT_TYPES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>
  <Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>
  <Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>
  <Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>
""" + "".join(
    f'  <Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>\n'
    for i in range(1, len(slides) + 1)
) + "</Types>"


ROOT_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>
</Relationships>"""


def presentation_xml():
    sld_ids = []
    for i in range(1, len(slides) + 1):
        sld_ids.append(f'<p:sldId id="{255+i}" r:id="rId{i+1}"/>')
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
 xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
 xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst>
  <p:sldIdLst>{''.join(sld_ids)}</p:sldIdLst>
  <p:sldSz cx="{W}" cy="{H}" type="screen16x9"/>
  <p:notesSz cx="6858000" cy="9144000"/>
  <p:defaultTextStyle/>
</p:presentation>"""


def presentation_rels():
    rels = ['<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>']
    for i in range(1, len(slides) + 1):
        rels.append(f'<Relationship Id="rId{i+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i}.xml"/>')
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{''.join(rels)}</Relationships>"""


SLIDE_MASTER = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
 xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
 xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
  <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld>
  <p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>
  <p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>
  <p:txStyles><p:titleStyle/><p:bodyStyle/><p:otherStyle/></p:txStyles>
</p:sldMaster>"""

SLIDE_MASTER_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/>
</Relationships>"""

SLIDE_LAYOUT = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
 xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
 xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" type="blank" preserve="1">
  <p:cSld name="Blank"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
  <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sldLayout>"""

SLIDE_LAYOUT_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/>
</Relationships>"""

THEME = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="ConversionTheme">
  <a:themeElements>
    <a:clrScheme name="Conversion"><a:dk1><a:srgbClr val="222222"/></a:dk1><a:lt1><a:srgbClr val="FFFFFF"/></a:lt1><a:dk2><a:srgbClr val="333333"/></a:dk2><a:lt2><a:srgbClr val="FBF7F2"/></a:lt2><a:accent1><a:srgbClr val="B21F24"/></a:accent1><a:accent2><a:srgbClr val="D4A017"/></a:accent2><a:accent3><a:srgbClr val="6C7A89"/></a:accent3><a:accent4><a:srgbClr val="8A6F70"/></a:accent4><a:accent5><a:srgbClr val="F2E6D8"/></a:accent5><a:accent6><a:srgbClr val="7A1D21"/></a:accent6><a:hlink><a:srgbClr val="0563C1"/></a:hlink><a:folHlink><a:srgbClr val="954F72"/></a:folHlink></a:clrScheme>
    <a:fontScheme name="YaHei"><a:majorFont><a:latin typeface="Microsoft YaHei"/><a:ea typeface="Microsoft YaHei"/></a:majorFont><a:minorFont><a:latin typeface="Microsoft YaHei"/><a:ea typeface="Microsoft YaHei"/></a:minorFont></a:fontScheme>
    <a:fmtScheme name="Conversion"><a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst><a:lnStyleLst><a:ln w="9525"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln></a:lnStyleLst><a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst><a:bgFillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:bgFillStyleLst></a:fmtScheme>
  </a:themeElements>
</a:theme>"""


def rels_to_layout():
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>
</Relationships>"""


with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml", CONTENT_TYPES)
    z.writestr("_rels/.rels", ROOT_RELS)
    z.writestr("ppt/presentation.xml", presentation_xml())
    z.writestr("ppt/_rels/presentation.xml.rels", presentation_rels())
    z.writestr("ppt/theme/theme1.xml", THEME)
    z.writestr("ppt/slideMasters/slideMaster1.xml", SLIDE_MASTER)
    z.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", SLIDE_MASTER_RELS)
    z.writestr("ppt/slideLayouts/slideLayout1.xml", SLIDE_LAYOUT)
    z.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", SLIDE_LAYOUT_RELS)
    for i, s in enumerate(slides, start=1):
        z.writestr(f"ppt/slides/slide{i}.xml", slide_xml(s))
        z.writestr(f"ppt/slides/_rels/slide{i}.xml.rels", rels_to_layout())

print(OUT.resolve())
