# -*- coding: utf-8 -*-
"""
ملف بيانات وشرائح الدرس الأول: تركيب الذرة (الصف الأول الإعدادي)
"""

LESSON1_TITLE = "الوحدة الأولى - الدرس الأول: تركيب الذرة"

ATOM_DIAGRAM_HTML = """
<div style="background:#ffffff; border:2px solid #cbd5e1; border-radius:16px; padding:20px; margin:15px 0; text-align:center;">
<div style="font-size:20px; font-weight:800; color:#1e3a8a; margin-bottom:15px;">رسم توضيحي لتركيب الذرة ومستويات الطاقة</div>

<div style="position:relative; width:320px; height:320px; margin:0 auto; display:flex; align-items:center; justify-content:center;">
<!-- المستوى الثالث M -->
<div style="position:absolute; width:310px; height:310px; border:2.5px dashed #0369a1; border-radius:50%;">
<span style="position:absolute; top:-14px; left:50%; transform:translateX(-50%); background:#ffffff; padding:0 6px; font-size:14px; font-weight:bold; color:#0369a1;">M</span>
<div style="position:absolute; top:50%; left:-10px; transform:translateY(-50%); width:20px; height:20px; background:#2563eb; color:#ffffff; border-radius:50%; font-size:15px; font-weight:bold; line-height:20px;">-</div>
</div>

<!-- المستوى الثاني L -->
<div style="position:absolute; width:220px; height:220px; border:2.5px dashed #0284c7; border-radius:50%;">
<span style="position:absolute; top:-14px; left:50%; transform:translateX(-50%); background:#ffffff; padding:0 6px; font-size:14px; font-weight:bold; color:#0284c7;">L</span>
<div style="position:absolute; top:50%; left:-10px; transform:translateY(-50%); width:20px; height:20px; background:#2563eb; color:#ffffff; border-radius:50%; font-size:15px; font-weight:bold; line-height:20px;">-</div>
<div style="position:absolute; top:50%; right:-10px; transform:translateY(-50%); width:20px; height:20px; background:#2563eb; color:#ffffff; border-radius:50%; font-size:15px; font-weight:bold; line-height:20px;">-</div>
<div style="position:absolute; bottom:-10px; left:50%; transform:translateX(-50%); width:20px; height:20px; background:#2563eb; color:#ffffff; border-radius:50%; font-size:15px; font-weight:bold; line-height:20px;">-</div>
</div>

<!-- المستوى الأول K -->
<div style="position:absolute; width:135px; height:135px; border:2.5px dashed #3b82f6; border-radius:50%;">
<span style="position:absolute; top:-14px; left:50%; transform:translateX(-50%); background:#ffffff; padding:0 6px; font-size:14px; font-weight:bold; color:#1d4ed8;">K</span>
<div style="position:absolute; top:50%; left:-10px; transform:translateY(-50%); width:20px; height:20px; background:#2563eb; color:#ffffff; border-radius:50%; font-size:15px; font-weight:bold; line-height:20px;">-</div>
<div style="position:absolute; top:50%; right:-10px; transform:translateY(-50%); width:20px; height:20px; background:#2563eb; color:#ffffff; border-radius:50%; font-size:15px; font-weight:bold; line-height:20px;">-</div>
</div>

<!-- النواة في المركز -->
<div style="position:relative; width:72px; height:72px; background:#fef2f2; border:3px solid #dc2626; border-radius:50%; display:flex; flex-wrap:wrap; align-items:center; justify-content:center; padding:6px; gap:3px; z-index:5;">
<span style="display:inline-block; width:20px; height:20px; background:#ef4444; color:#ffffff; border-radius:50%; font-size:14px; font-weight:bold; line-height:20px;">+</span>
<span style="display:inline-block; width:20px; height:20px; background:#64748b; color:#ffffff; border-radius:50%; font-size:13px; font-weight:bold; line-height:20px;">±</span>
<span style="display:inline-block; width:20px; height:20px; background:#64748b; color:#ffffff; border-radius:50%; font-size:13px; font-weight:bold; line-height:20px;">±</span>
<span style="display:inline-block; width:20px; height:20px; background:#ef4444; color:#ffffff; border-radius:50%; font-size:14px; font-weight:bold; line-height:20px;">+</span>
</div>
</div>

<!-- مفتاح الرسم -->
<div style="margin-top:18px; display:flex; flex-wrap:wrap; justify-content:center; gap:15px; font-size:17px; font-weight:bold; color:#1e293b;">
<span><span style="display:inline-block; width:18px; height:18px; background:#ef4444; color:#fff; border-radius:50%; text-align:center; line-height:18px; font-size:13px;">+</span> بروتون موجب (داخل النواة)</span>
<span><span style="display:inline-block; width:18px; height:18px; background:#64748b; color:#fff; border-radius:50%; text-align:center; line-height:18px; font-size:12px;">±</span> نيوترون متعادل (داخل النواة)</span>
<span><span style="display:inline-block; width:18px; height:18px; background:#2563eb; color:#fff; border-radius:50%; text-align:center; line-height:18px; font-size:14px;">-</span> إلكترون سالب (يدور حول النواة)</span>
</div>
</div>
"""

SLIDES = [
    {
        "title": "الشريحة ١: ما هي المادة؟ وتطور مفهوم الذرة",
        "html": """
<div class="card-green">
<div class="card-title">🟢 تعريفات أساسية</div>
<ul>
<li><b>المادة:</b> هي كل ما له كتلة وحجم ويشغل حيزاً من الفراغ.</li>
<li><b>الذرة:</b> هي وحدة بناء وتركيب جميع المواد، وهي متناهية الصغر لا تُرى بالعين المجردة.</li>
</ul>
</div>
<div class="card-yellow">
<div class="card-title">🟠 جهود العلماء في اكتشاف تركيب الذرة</div>
<ul>
<li><b>الفلاسفة اليونانيون:</b> افترضوا أن المادة تتكون من أجزاء صغيرة غير قابلة للانقسام سموها «الذرات».</li>
<li><b>العالم دالتون:</b> وضع أول نظرية علمية عن الذرة، واعتبرها كرة مصمتة غير قابلة للانقسام.</li>
<li><b>العالم إرنست رذرفورد:</b> وضع أول نموذج للذرة على أساس تجريبي، وأثبت أن الذرة ليست مصمتة بل معظمها فراغ وتحتوي في مركزها على نواة.</li>
</ul>
</div>
"""
    },
    {
        "title": "الشريحة ٢: الرسم التوضيحي ومكونات الذرة",
        "html": f"""
{ATOM_DIAGRAM_HTML}
<table>
<tr>
<th>الجسيم</th>
<th>مكانه في الذرة</th>
<th>الشحنة الكهربية</th>
<th>الكتلة</th>
</tr>
<tr>
<td style="color:#dc2626;">🔴 البروتونات</td>
<td>داخل النواة</td>
<td style="color:#dc2626;">موجبة (+)</td>
<td>كبيرة نسبياً</td>
</tr>
<tr>
<td style="color:#475569;">⚪ النيوترونات</td>
<td>داخل النواة</td>
<td style="color:#475569;">متعادلة (±)</td>
<td>كبيرة نسبياً</td>
</tr>
<tr>
<td style="color:#2563eb;">🔵 الإلكترونات</td>
<td>تدور حول النواة في مستويات الطاقة</td>
<td style="color:#2563eb;">سالبة (-)</td>
<td>ضئيلة جداً (تُهمل عند حساب الكتلة)</td>
</tr>
</table>
"""
    },
    {
        "title": "الشريحة ٣: أهم أسئلة «علل» على تركيب الذرة",
        "html": """
<div class="card-red">
<div class="card-title">💡 علل لما يأتي (أسئلة امتحانات هامة جداً):</div>
<ol>
<li><b>نواة الذرة موجبة الشحنة:</b><br>
لأنها تحتوي على بروتونات موجبة الشحنة ونيوترونات متعادلة الشحنة.</li>
<li><b>الذرة متعادلة كهربياً في حالتها العادية:</b><br>
لأن عدد البروتونات الموجبة داخل النواة يساوي عدد الإلكترونات السالبة التي تدور حولها.</li>
<li><b>تتركز كتلة الذرة في النواة:</b><br>
لضآلة كتلة الإلكترونات إذا ما قورنت بكتلة كل من البروتونات والنيوترونات داخل النواة.</li>
</ol>
</div>
"""
    },
    {
        "title": "الشريحة ٤: العدد الذري والعدد الكتلي",
        "html": """
<div class="card-green">
<div class="card-title">🟢 العدد الذري</div>
<ul>
<li><b>التعريف:</b> هو عدد البروتونات الموجبة الموجودة داخل نواة ذرة العنصر.</li>
<li><b>مكانه:</b> يُكتب <b>أسفل يسار</b> رمز العنصر (مثل: <span dir="ltr"><sub>11</sub>Na</span>).</li>
<li><b>القاعدة الذهبية:</b> العدد الذري = عدد البروتونات = عدد الإلكترونات (في الذرة المتعادلة).</li>
</ul>
</div>
<div class="card-blue">
<div class="card-title">🔵 العدد الكتلي</div>
<ul>
<li><b>التعريف:</b> هو مجموع أعداد البروتونات والنيوترونات الموجودة داخل نواة ذرة العنصر.</li>
<li><b>مكانه:</b> يُكتب <b>أعلى يسار</b> رمز العنصر (مثل: <span dir="ltr"><sup>23</sup>Na</span>).</li>
<li><b>قوانين الحساب:</b><br>
• العدد الكتلي = عدد البروتونات + عدد النيوترونات<br>
• عدد النيوترونات = العدد الكتلي - العدد الذري</li>
</ul>
</div>
<div class="card-yellow">
<div class="card-title">📌 مثال تطبيقي محلول: ذرة الصوديوم <span dir="ltr"><sup>23</sup><sub>11</sub>Na</span></div>
عدد البروتونات = <b>١١</b> &nbsp;|&nbsp; عدد الإلكترونات = <b>١١</b> &nbsp;|&nbsp; عدد النيوترونات = ٢٣ - ١١ = <b>١٢ نيوترون</b>.
</div>
"""
    },
    {
        "title": "الشريحة ٥: مستويات الطاقة وقواعد التوزيع الإلكتروني",
        "html": """
<div class="card-green">
<div class="card-title">🟢 مستويات الطاقة الرئيسية</div>
<ul>
<li><b>التعريف:</b> مناطق وهمية (مدارات) حول النواة تتحرك فيها الإلكترونات كلٌ حسب طاقته.</li>
<li><b>عددها:</b> ٧ مستويات في أثقل الذرات المعروفة، وتُرتب من الأقرب للنواة (الأقل طاقة) إلى الأبعد (الأعلى طاقة):</li>
</ul>
<div class="levels-banner" dir="ltr">K &nbsp;➔&nbsp; L &nbsp;➔&nbsp; M &nbsp;➔&nbsp; N &nbsp;➔&nbsp; O &nbsp;➔&nbsp; P &nbsp;➔&nbsp; Q</div>
</div>
<div class="card-yellow">
<div class="card-title">🟠 قواعد التوزيع الإلكتروني وأمثلة محلولة</div>
<ul>
<li>المستوى الأول (<b>K</b>) يتشبع بـ <b>٢ إلكترون</b> فقط، والمستوى الثاني (<b>L</b>) يتشبع بـ <b>٨ إلكترونات</b>.</li>
<li>لا يتحمل مستوى الطاقة الخارجي (الأخير) لأي ذرة أكثر من <b>٨ إلكترونات</b> (باستثناء المستوى الأول K).</li>
<li><b>الأكسجين (<span dir="ltr"><sub>8</sub>O</span>):</b> <span dir="ltr">K = 2 , L = 6</span></li>
<li><b>المغنيسيوم (<span dir="ltr"><sub>12</sub>Mg</span>):</b> <span dir="ltr">K = 2 , L = 8 , M = 2</span></li>
<li><b>الكلور (<span dir="ltr"><sub>17</sub>Cl</span>):</b> <span dir="ltr">K = 2 , L = 8 , M = 7</span></li>
</ul>
</div>
"""
    },
    {
        "title": "الشريحة ٦: النظائر (Isotopes)",
        "html": """
<div class="card-green">
<div class="card-title">🟢 تعريف النظائر</div>
هي صور مختلفة لذرات نفس العنصر تتفق في <b>العدد الذري</b> (عدد البروتونات) وتختلف في <b>العدد الكتلي</b> (بسبب اختلاف عدد النيوترونات في نواتها).
</div>
<div class="card-yellow">
<div class="card-title">📌 مثال: نظائر عنصر الهيدروجين الثلاثة (جميعها عددها الذري ١)</div>
<table>
<tr>
<th>اسم النظير</th>
<th>الرمز</th>
<th>عدد البروتونات</th>
<th>عدد النيوترونات</th>
<th>العدد الكتلي</th>
</tr>
<tr>
<td><b>البروتيوم</b></td>
<td dir="ltr"><sup>1</sup><sub>1</sub>H</td>
<td>١</td>
<td style="color:#dc2626;">٠ (لا يوجد)</td>
<td>١</td>
</tr>
<tr>
<td><b>الديوتيريوم</b></td>
<td dir="ltr"><sup>2</sup><sub>1</sub>H</td>
<td>١</td>
<td>١</td>
<td>٢</td>
</tr>
<tr>
<td><b>التريتيوم</b></td>
<td dir="ltr"><sup>3</sup><sub>1</sub>H</td>
<td>١</td>
<td style="color:#2563eb;">٢</td>
<td>٣</td>
</tr>
</table>
</div>
"""
    },
    {
        "title": "الشريحة ٧: قواعد كتابة الرموز الكيميائية وأهم العناصر",
        "html": """
<div class="card-blue">
<div class="card-title">🔵 قواعد كتابة رموز العناصر الكيميائية</div>
<ul>
<li>تُشتق رموز العناصر من أسمائها باللغة اللاتينية أو الإنجليزية.</li>
<li>يُكتب الرمز من حرف واحد كبير (<span dir="ltr">Capital</span>) مثل الكربون <span dir="ltr">C</span>.</li>
<li>إذا اشترك عنصران في الحرف الأول، يُضاف حرف ثانٍ صغير (<span dir="ltr">Small</span>) للتمييز بينهما مثل الكالسيوم <span dir="ltr">Ca</span>.</li>
</ul>
</div>
<table>
<tr>
<th>العنصر</th>
<th>الرمز</th>
<th>العنصر</th>
<th>الرمز</th>
<th>العنصر</th>
<th>الرمز</th>
</tr>
<tr>
<td>الهيدروجين</td>
<td dir="ltr">H</td>
<td>الكربون</td>
<td dir="ltr">C</td>
<td>الصوديوم</td>
<td dir="ltr">Na</td>
</tr>
<tr>
<td>الهيليوم</td>
<td dir="ltr">He</td>
<td>الكالسيوم</td>
<td dir="ltr">Ca</td>
<td>البوتاسيوم</td>
<td dir="ltr">K</td>
</tr>
<tr>
<td>الأكسجين</td>
<td dir="ltr">O</td>
<td>الكلور</td>
<td dir="ltr">Cl</td>
<td>الحديد</td>
<td dir="ltr">Fe</td>
</tr>
<tr>
<td>النيتروجين</td>
<td dir="ltr">N</td>
<td>المغنيسيوم</td>
<td dir="ltr">Mg</td>
<td>النحاس</td>
<td dir="ltr">Cu</td>
</tr>
</table>
"""
    }
]
