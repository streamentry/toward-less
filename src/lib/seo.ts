import { AUTHOR } from "../site";
import { localePath, withBase, type Lang } from "../i18n";
import type { Post } from "./posts";
import { topicsFor, type TopicId } from "./topics";

/** Stable public identities, independent of the selected language. */
export function ownerEntity(site: URL | undefined) {
  const url = new URL(localePath("en", "about/"), site).href;
  return { "@type": "Person", "@id": url + "#person", name: AUTHOR, url };
}

export function websiteEntity(site: URL | undefined) {
  const url = new URL(withBase(), site).href;
  return { "@type": "WebSite", "@id": url + "#website", name: "Toward Less", url };
}

/** Favor shared specific topics, with rarer topics carrying more weight. */
export function relatedPosts(post: Post, all: Post[], limit = 3): Post[] {
  const local = all.filter((item) => item.data.lang === post.data.lang && item.id !== post.id);
  const current = topicsFor(post);
  const counts = new Map<TopicId, number>();
  const candidates = local.map((item) => {
    const topics = topicsFor(item);
    for (const id of topics) counts.set(id, (counts.get(id) ?? 0) + 1);
    return { item, topics };
  });
  return candidates.map(({ item, topics }) => {
    const overlap = topics.filter((id) => current.includes(id));
    const score = overlap.reduce((sum, id) =>
      sum + (id === current[0] || id === topics[0] ? 2 : 1) / Math.sqrt(counts.get(id) ?? 1), 0);
    return { item, score };
  })
    .filter(({ score }) => score > 0)
    .sort((a, b) => b.score - a.score ||
      b.item.data.pubDatetime.getTime() - a.item.data.pubDatetime.getTime() ||
      a.item.id.localeCompare(b.item.id))
    .slice(0, limit).map(({ item }) => item);
}

export const seoCopy: Record<Lang, readonly [string, string]> = {
  "en": [
    "More on these topics",
    "Articles are available in 18 languages. AI tools assist with drafting and translation; not every translation has received native-speaker review. The editorial aim is to distinguish evidence from interpretation, link sources and correct substantive errors."
  ],
  "vi": [
    "Đọc thêm về các chủ đề này",
    "Bài viết có 18 ngôn ngữ. AI hỗ trợ soạn thảo và dịch thuật; không phải bản dịch nào cũng được người bản ngữ rà soát. Mục tiêu biên tập là phân biệt bằng chứng với diễn giải, dẫn nguồn và sửa những sai sót quan trọng."
  ],
  "zh": [
    "相关主题的更多文章",
    "本站文章提供18种语言版本。写作和翻译使用人工智能辅助，并非所有译文都经过母语使用者审阅。编辑目标是区分证据与解读、注明来源并纠正实质性错误。"
  ],
  "hi": [
    "इन विषयों पर और पढ़ें",
    "लेख 18 भाषाओं में उपलब्ध हैं। मसौदा लेखन और अनुवाद में AI की सहायता ली जाती है; हर अनुवाद की मातृभाषी वक्ता से समीक्षा नहीं हुई है। संपादकीय उद्देश्य प्रमाण और व्याख्या में अंतर करना, स्रोत जोड़ना और महत्वपूर्ण गलतियाँ सुधारना है।"
  ],
  "es": [
    "Más sobre estos temas",
    "Los artículos están disponibles en 18 idiomas. La IA ayuda a redactar y traducir; no todas las traducciones han sido revisadas por hablantes nativos. El objetivo editorial es distinguir las pruebas de la interpretación, enlazar las fuentes y corregir errores importantes."
  ],
  "ar": [
    "المزيد عن هذه الموضوعات",
    "تتوفر المقالات بـ18 لغة. تساعد أدوات الذكاء الاصطناعي في الصياغة والترجمة، ولم يراجع متحدثون أصليون جميع الترجمات. والهدف التحريري هو التمييز بين الأدلة والتفسير، وربط المصادر وتصحيح الأخطاء الجوهرية."
  ],
  "fr": [
    "À lire sur ces sujets",
    "Les articles sont disponibles en 18 langues. Des outils d’IA aident à la rédaction et à la traduction ; toutes les traductions n’ont pas été relues par des locuteurs natifs. L’objectif éditorial est de distinguer preuves et interprétation, de citer les sources et de corriger les erreurs importantes."
  ],
  "bn": [
    "এই বিষয়গুলো নিয়ে আরও পড়ুন",
    "লেখাগুলো ১৮টি ভাষায় পাওয়া যায়। খসড়া লেখা ও অনুবাদে AI সহায়তা করে; প্রতিটি অনুবাদ মাতৃভাষীর পর্যালোচনা পায়নি। সম্পাদকীয় লক্ষ্য হলো প্রমাণ ও ব্যাখ্যার পার্থক্য স্পষ্ট করা, উৎসের লিংক দেওয়া এবং গুরুত্বপূর্ণ ভুল সংশোধন করা।"
  ],
  "pt": [
    "Mais sobre estes temas",
    "Os artigos estão disponíveis em 18 idiomas. Ferramentas de IA auxiliam na redação e na tradução; nem todas as traduções foram revisadas por falantes nativos. O objetivo editorial é distinguir evidências de interpretação, indicar fontes e corrigir erros relevantes."
  ],
  "id": [
    "Bacaan lain tentang topik ini",
    "Artikel tersedia dalam 18 bahasa. AI membantu penyusunan draf dan penerjemahan; tidak semua terjemahan telah ditinjau penutur asli. Tujuan editorialnya adalah membedakan bukti dari interpretasi, mencantumkan sumber, dan memperbaiki kesalahan penting."
  ],
  "ur": [
    "ان موضوعات پر مزید پڑھیں",
    "مضامین 18 زبانوں میں دستیاب ہیں۔ مسودہ لکھنے اور ترجمے میں AI سے مدد لی جاتی ہے؛ تمام تراجم کا مادری زبان بولنے والوں نے جائزہ نہیں لیا۔ ادارتی مقصد شواہد اور تشریح میں فرق کرنا، ذرائع کے روابط دینا اور اہم غلطیوں کو درست کرنا ہے۔"
  ],
  "ja": [
    "関連するテーマの記事",
    "記事は18言語で読めます。下書きと翻訳にはAIを活用しており、すべての訳文が母語話者による確認を受けているわけではありません。編集上の目標は、証拠と解釈を区別し、出典を示し、重要な誤りを訂正することです。"
  ],
  "ko": [
    "이 주제의 다른 글",
    "글은 18개 언어로 제공됩니다. 초안과 번역에 AI 도구를 활용하며, 모든 번역이 원어민의 검토를 받은 것은 아닙니다. 편집의 목표는 증거와 해석을 구분하고 출처를 연결하며 중요한 오류를 바로잡는 것입니다."
  ],
  "th": [
    "อ่านเพิ่มเติมในหัวข้อเหล่านี้",
    "บทความมีให้เลือกอ่าน 18 ภาษา มีการใช้ AI ช่วยร่างและแปล โดยไม่ใช่ทุกฉบับแปลที่ผ่านการตรวจทานจากเจ้าของภาษา เป้าหมายด้านบรรณาธิการคือแยกหลักฐานจากการตีความ ระบุแหล่งที่มา และแก้ไขข้อผิดพลาดสำคัญ"
  ],
  "ms": [
    "Bacaan lanjut tentang topik ini",
    "Artikel tersedia dalam 18 bahasa. AI membantu penyediaan draf dan terjemahan; tidak semua terjemahan telah disemak oleh penutur asli. Matlamat editorial ialah membezakan bukti daripada tafsiran, memautkan sumber dan membetulkan kesilapan penting."
  ],
  "ru": [
    "Другие статьи по этим темам",
    "Статьи доступны на 18 языках. ИИ помогает готовить черновики и переводы; не все переводы проверены носителями языка. Редакционная цель — отличать доказательства от интерпретации, указывать источники и исправлять существенные ошибки."
  ],
  "mr": [
    "या विषयांवर आणखी वाचा",
    "लेख १८ भाषांत उपलब्ध आहेत. मसुदा लेखन व भाषांतरासाठी AI ची मदत घेतली जाते; प्रत्येक भाषांतराचे मातृभाषिकाकडून परीक्षण झालेले नाही. पुरावा आणि अर्थ लावणे यांतील फरक स्पष्ट करणे, स्रोत जोडणे आणि महत्त्वाच्या चुका दुरुस्त करणे हे संपादकीय उद्दिष्ट आहे."
  ],
  "fa": [
    "مطالب بیشتر دربارهٔ این موضوع‌ها",
    "مقاله‌ها به ۱۸ زبان در دسترس‌اند. ابزارهای هوش مصنوعی در تهیهٔ پیش‌نویس و ترجمه کمک می‌کنند؛ همهٔ ترجمه‌ها به‌دست گویشوران بومی بازبینی نشده‌اند. هدف تحریریه تفکیک شواهد از تفسیر، پیوند به منابع و اصلاح خطاهای مهم است."
  ]
};
