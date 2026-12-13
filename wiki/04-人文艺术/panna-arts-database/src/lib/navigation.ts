export interface Subcategory {
  id: string;
  title: string;
  slug: string;
}

export interface Category {
  id: string;
  title: string;
  slug: string;
  subcategories: Subcategory[];
}

export const categories: Category[] = [
  {
    id: '00-FoundationStudies',
    title: '基础学部',
    slug: 'foundation-studies',
    subcategories: [
      { id: '01-DrawingFoundation', title: '素描基础', slug: 'drawing-foundation' },
      { id: '02-DesignFoundation', title: '设计基础', slug: 'design-foundation' },
      { id: '03-SpatialDynamics', title: '空间动态', slug: 'spatial-dynamics' },
      { id: '04-CriticalTheoryIntro', title: '批判理论导论', slug: 'critical-theory' },
      { id: '05-ArtHistorySurvey', title: '艺术史概论', slug: 'art-history-survey' },
    ],
  },
  {
    id: '01-FineArts',
    title: '美术学类',
    slug: 'fine-arts',
    subcategories: [
      { id: '01-Painting', title: '绘画', slug: 'painting' },
      { id: '02-Sculpture', title: '雕塑', slug: 'sculpture' },
      { id: '03-Calligraphy', title: '书法学', slug: 'calligraphy' },
      { id: '04-ChinesePainting', title: '中国画', slug: 'chinese-painting' },
      { id: '05-Printmaking', title: '版画', slug: 'printmaking' },
      { id: '06-Photography', title: '摄影', slug: 'photography' },
      { id: '07-Illustration', title: '插画', slug: 'illustration' },
      { id: '08-Ceramics', title: '陶瓷', slug: 'ceramics' },
      { id: '09-PerformanceArt', title: '行为艺术', slug: 'performance-art' },
    ],
  },
  {
    id: '02-Design',
    title: '设计学类',
    slug: 'design',
    subcategories: [
      { id: '01-VisualCommunication', title: '视觉传达设计', slug: 'visual-communication' },
      { id: '02-EnvironmentDesign', title: '环境设计', slug: 'environment-design' },
      { id: '03-ProductDesign', title: '产品设计', slug: 'product-design' },
      { id: '04-FashionDesign', title: '服装与服饰设计', slug: 'fashion-design' },
      { id: '05-DigitalMediaArt', title: '数字媒体艺术', slug: 'digital-media-art' },
      { id: '06-IndustrialDesign', title: '工业设计', slug: 'industrial-design' },
      { id: '07-JewelryDesign', title: '珠宝设计', slug: 'jewelry-design' },
      { id: '08-TextileDesign', title: '纺织品设计', slug: 'textile-design' },
      { id: '09-Architecture', title: '建筑学', slug: 'architecture' },
    ],
  },
  {
    id: '03-MusicDance',
    title: '音乐与舞蹈学类',
    slug: 'music-dance',
    subcategories: [
      { id: '01-MusicPerformance', title: '音乐表演', slug: 'music-performance' },
      { id: '02-Musicology', title: '音乐学', slug: 'musicology' },
      { id: '03-Dance', title: '舞蹈学', slug: 'dance' },
      { id: '04-Choreography', title: '舞蹈编导', slug: 'choreography' },
      { id: '05-Composition', title: '作曲', slug: 'composition' },
      { id: '06-MusicalTheatre', title: '音乐剧', slug: 'musical-theatre' },
    ],
  },
  {
    id: '04-TheatreFilmTV',
    title: '戏剧与影视学类',
    slug: 'theatre-film-tv',
    subcategories: [
      { id: '01-Drama', title: '戏剧学', slug: 'drama' },
      { id: '02-FilmDirecting', title: '戏剧影视导演', slug: 'film-directing' },
      { id: '03-Broadcasting', title: '广播电视编导', slug: 'broadcasting' },
      { id: '04-Animation', title: '动画', slug: 'animation' },
      { id: '05-FilmProduction', title: '影视制作', slug: 'film-production' },
      { id: '06-Screenwriting', title: '编剧', slug: 'screenwriting' },
      { id: '07-SoundDesign', title: '声音设计', slug: 'sound-design' },
      { id: '08-StageDesign', title: '舞台设计', slug: 'stage-design' },
    ],
  },
  {
    id: '05-ArtTheory',
    title: '艺术学理论类',
    slug: 'art-theory',
    subcategories: [
      { id: '01-ArtHistory', title: '艺术史论', slug: 'art-history' },
      { id: '02-ArtManagement', title: '艺术管理', slug: 'art-management' },
    ],
  },
  {
    id: '06-NewMediaArts',
    title: '新媒体艺术类',
    slug: 'new-media-arts',
    subcategories: [
      { id: '01-PhotographyMedia', title: '摄影媒体', slug: 'photography-media' },
      { id: '02-GameDesign', title: '游戏设计', slug: 'game-design' },
      { id: '03-VR-AR-Art', title: '虚拟现实与增强现实艺术', slug: 'vr-ar-art' },
      { id: '04-InteractiveArt', title: '交互艺术', slug: 'interactive-art' },
      { id: '05-InstallationArt', title: '装置艺术', slug: 'installation-art' },
    ],
  },
  {
    id: '07-ArtInstituteGlobal',
    title: '全球艺术院校',
    slug: 'art-institutes',
    subcategories: [
      { id: '01-NorthAmerica', title: '北美地区', slug: 'north-america' },
      { id: '02-UK-Europe', title: '英国与欧洲', slug: 'uk-europe' },
      { id: '03-AsiaPacific', title: '亚太地区', slug: 'asia-pacific' },
      { id: '04-OtherRegions', title: '其他区域', slug: 'other-regions' },
    ],
  },
  {
    id: '08-ArtEducation',
    title: '艺术教育类',
    slug: 'art-education',
    subcategories: [
      { id: '01-ArtEducation', title: '艺术教育', slug: 'art-education' },
      { id: '02-HigherArtEducation', title: '高等艺术教育', slug: 'higher-art-education' },
    ],
  },
  {
    id: '09-CuratorialMuseum',
    title: '策展与博物馆类',
    slug: 'curatorial-museum',
    subcategories: [
      { id: '01-CuratorialStudies', title: '策展研究', slug: 'curatorial-studies' },
      { id: '02-MuseumStudies', title: '博物馆学', slug: 'museum-studies' },
    ],
  },
  {
    id: '10-Interdisciplinary',
    title: '跨学科艺术类',
    slug: 'interdisciplinary',
    subcategories: [
      { id: '01-ArtAndTechnology', title: '艺术与技术', slug: 'art-and-technology' },
      { id: '02-SocialPracticeArt', title: '社会实践艺术', slug: 'social-practice-art' },
    ],
  },
  {
    id: '11-ThematicCollections',
    title: '主题专题集',
    slug: 'thematic-collections',
    subcategories: [
      { id: '01-MadhyamakaYogacaraArt', title: '中观与唯识艺术', slug: 'madhyamaka-yogacara-art' },
      { id: '02-ArtMovements', title: '艺术流派全景', slug: 'art-movements' },
      { id: '03-ArtHistoryChronicles', title: '艺术史长廊', slug: 'art-history-chronicles' },
      { id: '04-ArtBusinessInsights', title: '艺术商业与市场', slug: 'art-business-insights' },
      { id: '05-ArtEntrepreneurship', title: '艺术创业指南', slug: 'art-entrepreneurship' },
      { id: '06-ArtMediaCreator', title: '艺术自媒体与传播', slug: 'art-media-creator' },
    ],
  },
];

export function getCategoryBySlug(slug: string): Category | undefined {
  return categories.find((c) => c.slug === slug);
}

export function getSubcategoryBySlug(categorySlug: string, subcategorySlug: string): Subcategory | undefined {
  const category = getCategoryBySlug(categorySlug);
  return category?.subcategories.find((s) => s.slug === subcategorySlug);
}

export function getCategoryById(id: string): Category | undefined {
  return categories.find((c) => c.id === id);
}

export function getSubcategoryById(categoryId: string, subcategoryId: string): Subcategory | undefined {
  const category = getCategoryById(categoryId);
  return category?.subcategories.find((s) => s.id === subcategoryId);
}

export const categorySlugMap: Record<string, string> = {};
export const subcategorySlugMap: Record<string, string> = {};
export const reverseCategorySlugMap: Record<string, string> = {};
export const reverseSubcategorySlugMap: Record<string, { categoryId: string; subcategoryId: string }> = {};

for (const cat of categories) {
  categorySlugMap[cat.id] = cat.slug;
  reverseCategorySlugMap[cat.slug] = cat.id;
  for (const sub of cat.subcategories) {
    subcategorySlugMap[sub.id] = sub.slug;
    reverseSubcategorySlugMap[sub.slug] = { categoryId: cat.id, subcategoryId: sub.id };
  }
}
