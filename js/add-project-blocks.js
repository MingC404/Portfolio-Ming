import { categories, visibleProjects } from './project-list.js';
import { createProjectActions } from './project-actions.js';

function projectElement(project) {
  const isBuddHomeCard = project.id === 'budd' && document.querySelector('#home-project-categories');
  const hasLinkedHomeCard = ['nyc-ferry', 'budd', 'residential', 'station-market', 'luantai-xizhao', 'historical-maps', '30daymapchallenge', 'song-architecture', 'biennale-yuan', 'literature-museum', 'redtory-redevelopment', 'nanjing-walls'].includes(project.id) && project.mainLink && document.querySelector('#home-project-categories');
  const article = document.createElement('article');
  article.className = 'project-block';
  article.dataset.project = project.id;
  let cover;
  if (project.titleImageLink) {
    const image = document.createElement('img');
    image.className = 'project-thumbnail'; image.src = project.titleImageLink;
    image.alt = project.name; image.loading = 'lazy';
    cover = image;
  } else {
    cover = document.createElement('div');
    cover.className = 'project-thumbnail project-cover-placeholder';
    cover.setAttribute('aria-hidden', 'true');
  }
  if (hasLinkedHomeCard) {
    const coverLink = document.createElement('a');
    coverLink.href = project.mainLink;
    if (!project.titleImageLink) coverLink.setAttribute('aria-label', project.name);
    coverLink.append(cover); article.append(coverLink);
  } else article.append(cover);
  if (project.coverNote) {
    const note = document.createElement('p'); note.className = 'small-text';
    note.textContent = project.coverNote; article.append(note);
  }
  const title = document.createElement('h3');
  title.className = 'project-title'; title.textContent = project.name; article.append(title);
  if (hasLinkedHomeCard) {
    const titleLink = document.createElement('a');
    titleLink.href = project.mainLink; titleLink.textContent = project.name; title.replaceChildren(titleLink);
  }
  const description = document.createElement('p');
  description.className = 'regular-text'; description.textContent = project.description;
  article.append(description);
  if (!isBuddHomeCard && (project.tags?.length || project.role || project.format)) {
    const meta = document.createElement('p'); meta.className = 'small-text';
    meta.textContent = [...(project.tags || []), project.format, project.role].filter(Boolean).join(' | ');
    article.append(meta);
  }
  if (project.actions && document.querySelector('#home-project-categories')) {
    article.append(createProjectActions(project));
  } else if (project.mainLink) {
    const view = document.createElement('a');
    view.className = 'project-view'; view.href = project.mainLink; view.textContent = 'view';
    view.setAttribute('aria-label', 'view ' + project.name); article.append(view);
  }
  return article;
}
const lists = document.querySelector('#home-project-categories, #project-categories');
if (lists) {
  categories.forEach(category => {
    const section = document.createElement('section'); section.id = category.id;
    section.className = 'projects-group category-section';
    const title = document.createElement('h2');
    title.className = 'projects-group-title'; title.textContent = category.name; section.append(title);
    const grid = document.createElement('div'); grid.className = 'project-blocks-group';
    visibleProjects.filter(project => project.category === category.id).forEach(project => grid.append(projectElement(project)));
    section.append(grid); lists.append(section);
  });
  const revealCategory = () => {
    const target = document.getElementById(location.hash.slice(1));
    if (target?.classList.contains('category-section')) target.scrollIntoView({ block: 'start' });
  };
  window.addEventListener('hashchange', revealCategory);
  document.fonts.ready.then(revealCategory);
}
