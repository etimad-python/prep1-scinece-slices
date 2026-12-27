# -*- coding: utf-8 -*-
"""
ملف بيانات وشرائح الدرس الأول: تركيب الذرة (الصف الأول الإعدادي)
يُستدعى داخل التطبيق الرئيسي app.py
"""

LESSON1_TITLE = "الوحدة الأولى - الدرس الأول: تركيب الذرة"

# رسم توضيحي SVG للذرة والنواة والبروتونات والنيوترونات والإلكترونات ومستويات الطاقة
ATOM_SVG_DIAGRAM = """
<div style="text-align:center; margin: 15px 0; background: #ffffff; padding: 15px; border-radius: 16px; border: 2px solid #cbd5e1;">
<svg width="100%" height="360" viewBox="0 0 650 360" xmlns="http://w3.org">
  <rect x="5" y="5" width="640" height="350" rx="15" fill="#f8fafc" stroke="#e2e8f0" stroke-width="2"/>

  <!-- مستويات الطاقة -->
  <circle cx="325" cy="180" r="75" fill="none" stroke="#3b82f6" stroke-width="2.5" stroke-dasharray="6,4"/>
  <circle cx="325" cy="180" r="120" fill="none" stroke="#0284c7" stroke-width="2.5" stroke-dasharray="6,4"/>
  <circle cx="325" cy="180" r="160" fill="none" stroke="#0369a1" stroke-width="2.5" stroke-dasharray="6,4"/>

  <!-- تسمية مستويات الطاقة -->
  <text x="325" y="98" font-family="Cairo, Tahoma, Arial" font-size="14" font-weight="bold" fill="#1d4ed8" text-anchor="middle">المستوى الأول (K)</text>
  <text x="325" y="53" font-family="Cairo, Tahoma, Arial" font-size="14" font-weight="bold" fill="#0369a1" text-anchor="middle">المستوى الثاني (L)</text>
  <text x="325" y="16" font-family="Cairo, Tahoma, Arial" font-size="14" font-weight="bold" fill="#1e3a8a" text-anchor="middle">المستوى الثالث (M)</text>

  <!-- النواة في المركز -->
  <circle cx="325" cy="180" r="36" fill="#fef2f2" stroke="#dc2626" stroke-width="3"/>

  <!-- البروتونات (+) داخل النواة -->
  <circle cx="315" cy="170" r="10" fill="#ef4444"/>
  <text x="315" y="175" font-family="Arial" font-size="14" font-weight="bold" fill="white" text-anchor="middle">+</text>

  <circle cx="335" cy="188" r="10" fill="#ef4444"/>
  <text x="335" y="193" font-family="Arial" font-size="14" font-weight="bold" fill="white" text-anchor="middle">+</text>

  <circle cx="313" cy="190" r="10" fill="#ef4444"/>
  <text x="313" y="195" font-family="Arial" font-size="14" font-weight="bold" fill="white" text-anchor="middle">+</text>

  <!-- النيوترونات (±) داخل النواة -->
  <circle cx="336" cy="168" r="10" fill="#64748b"/>
  <text x="336" y="173" font-family="Arial" font-size="13" font-weight="bold" fill="white" text-anchor="middle">±</text>

  <circle cx="325" cy="180" r="10" fill="#64748b"/>
  <text x="325" y="185" font-family="Arial" font-size="13" font-weight="bold" fill="white" text-anchor="middle">±</text>

  <!-- الإلكترونات (-) تدور حول النواة -->
  <circle cx="250" cy="180" r="10" fill="#2563eb"/>
  <text x="250" y="185" font-family="Arial" font-size="16" font-weight="bold" fill="white" text-anchor="middle">-</text>

  <circle cx="400" cy="180" r="10" fill="#2563eb"/>
  <text x="400" y="185" font-family="Arial" font-size="16" font-weight="bold" fill="white" text-anchor="middle">-</text>

  <circle cx="205" cy="180" r="10" fill="#2563eb"/>
  <text x="205" y="185" font-family="Arial" font-size="16" font-weight="bold" fill="white" text-anchor="middle">-</text>

  <circle cx="445" cy="180" r="10" fill="#2563eb"/>
  <text x="445" y="185" font-family="Arial" font-size="16" font-weight="bold" fill="white" text-anchor="middle">-</text>

  <circle cx="240" cy="95" r="10" fill="#2563eb"/>
  <text x="240" y="100" font-family="Arial" font-size="16" font-weight="bold" fill="white" text-anchor="middle">-</text>

  <circle cx="410" cy="265" r="10" fill="#2563eb"/>
  <text x="410" y="270" font-family="Arial" font-size="16" font-weight="bold" fill="white" text-anchor="middle">-</text>

  <circle cx="165" cy="180" r="10" fill="#2563eb"/>
  <text x="165" y="185" font-family="Arial" font-size="16" font-weight="bold" fill="white" text-anchor="middle">-</text>

  <!-- النواة -->
  <line x1="355" y1="205" x2="480" y2="280" stroke="#dc2626" stroke-width="2"/>
  <rect x="470" y="275" width="160" height="62" rx="8" fill="#fef2f2" stroke="#dc2626" stroke-width="1.5"/>
  <text x="550" y="298" font-family="Cairo, Tahoma, Arial" font-size="15" font-weight="bold" fill="#991b1b" text-anchor="middle">النواة (موجبة الشحنة)</text>
  <text x="550" y="322" font-family="Cairo, Tahoma, Arial" font-size="13" fill="#7f1d1d" text-anchor="middle">بها بروتونات (+) ونيوترونات (±)</text>

  <!-- الإلكترونات -->
  <line x1="165" y1="180" x2="115" y2="120" stroke="#2563eb" stroke-width="2"/>
  <rect x="18" y="65" width="165" height="62" rx="8" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="100" y="88" font-family="Cairo, Tahoma, Arial" font-size="15" font-weight="bold" fill="#1e40af" text-anchor="middle">الإلكترونات (سالبة -)</text>
  <text x="100" y="112" font-family="Cairo, Tahoma, Arial" font-size="13" fill="#1e3a8a" text-anchor="middle">تدور حول النواة بسرعة فائقة</text>

  <!-- دليل الألوان -->
  <rect x="18" y="265" width="175" height="75" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <circle cx="172" cy="285" r="7" fill="#ef4444"/>
  <text x="155" y="290" font-family="Cairo, Tahoma, Arial" font-size="13" font-weight="bold" fill="#334155" text-anchor="end">بروتون موجب (+)</text>

  <circle cx="172" cy="306" r="7" fill="#64748b"/>
  <text x="155" y="311" font-family="Cairo, Tahoma, Arial" font-size="13" font-weight="bold" fill="#334155" text-anchor="end">نيوترون متعادل (±)</text>

  <circle cx="172" cy="327" r="7" fill="#2563eb"/>
  <text x="155" y="332" font-family="Cairo, Tahoma, Arial" font-size="13" font-weight="bold" fill="#334155" text-anchor="end">إلكترون سالب (-)</text>
</svg>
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
        {ATOM_SVG_DIAGRAM}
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
                    <td style="color:#16a34a;">١</td>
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
