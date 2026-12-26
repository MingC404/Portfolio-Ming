// Sidebar and grouped cards share the same non-deferred project order.
export const categories = [
  { id: 'urban-spatial-analytics', name: 'Urban Analytics' },
  { id: 'mapping-geospatial-ai', name: 'Mapping & GIS' },
  { id: 'architecture-urban-design', name: 'Architectural Design' },
  { id: 'heritage-research-conservation', name: 'Historic Preservation' },
  { id: 'personal-creative-projects', name: 'Personal Projects' },
];
export const projects = [
  {
    id: 'nyc-ferry', category: categories[0].id, name: 'NYC Ferry Delay Prediction',
    description: 'Predicting severe departure delays on NYC Ferry and tracing how delays build, carry over, and recover from stop to stop.',
    mainLink: new URL('../blog-posts/nyc-ferry.html', import.meta.url).href,
    actions: [
      { label: 'Report', icon: 'description', href: 'https://mingc404.github.io/nyc-ferry-delay/nyc-ferry.html' },
      { label: 'Explore', icon: 'explore', href: 'https://sujankakumanu.com/musa-8010-nycedc/' },
      { label: 'GitHub', icon: 'code', href: 'https://github.com/MingC404/nyc-ferry-delay' },
    ],
    titleImageLink: new URL('../assets/thumbnails/nyc-ferry.webp', import.meta.url).href,
    selectedOrder: 1, status: 'published',
  },
  { id: 'fire-alarms', category: categories[0].id, name: 'Philadelphia False Fire Alarm Prediction', description: 'A project on predicting false fire alarms in Philadelphia.' },
  { id: 'statistics-coursework', category: categories[0].id, name: 'Statistical & Data Mining Coursework', description: 'Coursework in statistical analysis and data mining.', needs: ['Choose specific assignments'] },
  {
    id: 'historical-maps', category: categories[1].id, name: 'Historical Map Registration',
    description: 'Aligning nineteenth-century charts of New York Harbor with a modern basemap to compare historical and present-day shorelines.',
    mainLink: 'https://mingc404.github.io/historical-harbor-ai/',
    titleImageLink: new URL('../assets/thumbnails/historical-map-registration-cover.jpg', import.meta.url).href,
    selectedOrder: 2, status: 'published',
  },
  // Cover: 24 real tiles from the gallery visual index, in its grayscale treatment.
  { id: '30daymapchallenge', category: categories[1].id, name: '30DayMapChallenge', mainLink: 'https://mingc404.github.io/30DayMapChallenge/', titleImageLink: 'assets/thumbnails/30daymapchallenge-mosaic.jpg', description: 'A gallery of maps from the 30DayMapChallenge.', status: 'published' },
  { id: 'nj-trip-planner', category: categories[1].id, name: 'New Jersey Trip Planner', description: 'A trip planning project for New Jersey.' },
  { id: 'eurosat', category: categories[1].id, name: 'EuroSAT Land Cover Classification', status: 'deferred' },
  {
    id: 'literature-museum', category: categories[2].id, name: 'Nanjing World Literature Salon',
    description: 'A literary exhibition and gathering space set within a renovated courtyard in Nanjing.',
    mainLink: new URL('../blog-posts/nanjing-world-literature-salon.html', import.meta.url).href,
    titleImageLink: new URL('../assets/thumbnails/world-literature-salon-aerial-cover.webp', import.meta.url).href,
    status: 'published',
  },
  {
    id: 'budd', category: categories[2].id, name: 'Budd Works Adaptive Reuse',
    location: 'Philadelphia, PA', tags: ['Real Estate Development'],
    format: 'Real estate development course proposal',
    by: 'Ming Cao, working in a team of six',
    role: 'Tenant and market analysis, with contributions to marketing and leasing',
    description: 'A team proposal to adapt a former industrial facility in Philadelphia for biomanufacturing, life sciences labs, and neighborhood retail.',
    mainLink: new URL('../blog-posts/budd-works-adaptive-reuse.html', import.meta.url).href,
    titleImageLink: new URL('../assets/thumbnails/budd-works-adaptive-reuse-cover.webp', import.meta.url).href,
    status: 'published',
  },
  {
    id: 'redtory-redevelopment', category: categories[2].id, name: 'Redtory Redevelopment',
    description: 'Feasibility and preliminary design studies for the redevelopment of Guangzhou’s former Redtory industrial site.',
    mainLink: new URL('../blog-posts/redtory-redevelopment.html', import.meta.url).href,
    titleImageLink: new URL('../assets/thumbnails/redtory-thumbnail.webp', import.meta.url).href,
    status: 'published',
  },
  {
    id: 'station-market', category: categories[2].id, name: 'Crab Field Transit Hub', originalTitle: '蟹田车站',
    description: 'A multimodal transit hub with a market where passengers can discover local crab and farm products while waiting or changing modes.',
    mainLink: new URL('../blog-posts/crab-field-transit-hub.html', import.meta.url).href,
    titleImageLink: new URL('../assets/thumbnails/crab-field-transit-hub.webp', import.meta.url).href,
    status: 'published',
  },
  {
    id: 'residential', category: categories[2].id, name: 'Courtyard Housing', originalTitle: '曲水别院',
    description: 'A courtyard housing plan for an island in the Yangtze River in Nanjing, drawing on traditional homes of the lower Yangtze and informed by thermal performance, daylight, and ventilation studies.',
    mainLink: new URL('../blog-posts/courtyard-housing.html', import.meta.url).href,
    titleImageLink: new URL('../assets/thumbnails/courtyard-housing.webp', import.meta.url).href,
    status: 'published',
  },
  { id: 'baochuanchang', category: categories[3].id, name: 'Baochuanchang Reconstruction Study', description: 'A reconstruction study of Baochuanchang.', originalTitle: '宝船厂复原研究', format: 'Master’s thesis', selectedOrder: 3, needs: ['Confirm formal English thesis title'] },
  { id: 'bhaktapur', category: categories[3].id, name: 'Bhaktapur', format: 'Undergraduate thesis', description: 'An undergraduate architecture thesis focusing on religious space and everyday life.', needs: ['Confirm formal English thesis title'] },
  {
    id: 'nanjing-walls', category: categories[3].id, name: 'Outer Wall Conservation',
    description: 'A conservation plan for Nanjing’s Ming-era outer wall, using field surveys and historical research to define protection zones and guide development along its route.',
    mainLink: new URL('../blog-posts/nanjing-outer-wall.html', import.meta.url).href,
    titleImageLink: new URL('../assets/projects/city-wall-conservation-plan/outer-wall-cover-conservation.webp', import.meta.url).href,
    status: 'published',
  },
  {
    id: 'song-architecture', category: categories[3].id, name: 'From Song Paintings to Timber Frames', originalTitle: '宋式营造',
    format: 'Architectural History & Design',
    description: 'A hilltop pavilion and garden design that draws on Song landscape paintings and traditional timber construction.',
    mainLink: new URL('../blog-posts/building-in-the-song-style.html', import.meta.url).href,
    titleImageLink: new URL('../assets/thumbnails/song.webp', import.meta.url).href,
    status: 'published',
  },
  { id: 'heritage-survey', category: categories[3].id, name: 'Historic Building Survey', description: 'A measured survey of Wanghe Lou (Crane-Watching Tower), a historic courtyard residence near the Qinhuai River (Nanjing’s historic city waterway). The survey documents its courtyard layout and timber construction.', titleImageLink: new URL('../assets/thumbnails/historic-building-survey.webp', import.meta.url).href },
  {
    id: 'luantai-xizhao', category: categories[3].id, name: 'Phoenix Stage at Dusk', originalTitle: '鸾台夕照',
    format: 'Heritage Conservation & Adaptive Reuse',
    description: 'An open-air museum proposal for Nanjing’s Little West Lake neighborhood, connecting historic courtyards and a former temple site through brickwork, water, and spaces for performance.',
    mainLink: new URL('../blog-posts/phoenix-stage-at-dusk.html', import.meta.url).href,
    titleImageLink: new URL('../assets/thumbnails/phoenix-stage-at-dusk.webp', import.meta.url).href,
    status: 'published',
  },
  { id: 'subaru-wrx', category: categories[4].id, name: 'Subaru WRX Repair Data Analysis', description: 'An analysis of Subaru WRX repair data.' },
  { id: 'jellynerds', category: categories[4].id, name: 'Jellynerds', description: 'A Chinese-language art history podcast and related creative work.' },
  { id: 'biennale-yuan', category: categories[4].id, name: 'Yuan’er (Courtyard Life)', description: 'Drawings for the China Pavilion at the 2021 Venice Architecture Biennale, exploring Yuan’er (Courtyard Life) through a historic space in the Forbidden City.', mainLink: new URL('../blog-posts/yuaner-courtyard-life.html', import.meta.url).href, titleImageLink: new URL('../assets/thumbnails/yuaner.webp', import.meta.url).href, format: 'Exhibition Collaboration', status: 'published' },
].map(project => ({ status: 'pending', mainLink: '', titleImageLink: '', needs: [], ...project }));
export const visibleProjects = projects.filter(project => project.status !== 'deferred');
export const publishedProjects = projects.filter(project => project.status === 'published' && project.mainLink);
export const selectedProjects = publishedProjects.filter(project => project.selectedOrder && project.titleImageLink)
  .sort((a, b) => a.selectedOrder - b.selectedOrder);
