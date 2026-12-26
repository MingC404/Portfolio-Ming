import { categories, visibleProjects } from './project-list.js';
import { htmlToElement } from './util-html-to-el.js';
import { createProjectActions } from './project-actions.js';

// Retained for existing archived project pages.
export function createLinkButtons(mainLink, githubLink, appLink, markdownLink) {
  const links = [[mainLink, 'view'], [githubLink, 'GitHub'], [appLink, 'Product'], [markdownLink, 'Read']];
  const group = document.createElement('div');
  group.className = 'project-buttons-group';
  for (const [href, text] of links) {
    if (!href) continue;
    const link = document.createElement('a');
    link.href = href; link.textContent = text; link.className = 'button-link'; group.append(link);
  }
  return group;
}

const prefix = new URL('../', import.meta.url).pathname;
const sidebar = document.querySelector('#sidebar');
const main = document.querySelector('#main');
const toggle = document.querySelector('#sidebar-toggle');
// Older archive pages used a div for this control.
if (toggle.tagName !== 'BUTTON') { toggle.setAttribute('role', 'button'); toggle.tabIndex = 0; }
toggle.setAttribute('aria-controls', 'sidebar-main');
// Use JL's original Material Symbols and its open/closed icon states.
const toggleToOpenHTML = '<span class="material-symbols-outlined" aria-hidden="true">menu</span>';
const toggleToCloseHTML = '<span class="material-symbols-outlined" aria-hidden="true">menu_open</span>';
if (!document.querySelector('link[href*="family=Material+Symbols+Outlined"]')) {
  const icons = document.createElement('link'); icons.rel = 'stylesheet';
  icons.href = 'https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@48,400,0,0';
  document.head.append(icons);
}
const contactLinks = `
  <a href="https://github.com/MingC404" target="_blank" rel="noopener noreferrer">
    <svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82A7.65 7.65 0 0 1 8 3.83c.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8Z"/></svg>
    GitHub
  </a>
  <a href="https://www.linkedin.com/in/mingcao404/" target="_blank" rel="noopener noreferrer">
    <svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="2" cy="2" r="1.8"/><path d="M.45 5h3.1v10H.45zM6 5h3v1.4C9.5 5.45 10.6 4.7 12 4.7c3 0 3.6 1.9 3.6 4.6V15h-3.1V9.9c0-1.2-.1-2.5-1.65-2.5S9.1 8.6 9.1 9.85V15H6z"/></svg>
    LinkedIn
  </a>
  <a href="mailto:mingcao.urban@gmail.com" aria-label="Email mingcao.urban@gmail.com">
    <svg viewBox="0 0 16 16" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round" d="M1 3h14v10H1z M1 3l7 6 7-6"/></svg>
    Email
  </a>
`;

const resumeContacts = document.getElementById('resume-contacts');
if (resumeContacts) resumeContacts.innerHTML = contactLinks;

const content = htmlToElement(`
  <div class="sidebar-main" id="sidebar-main">
    <p class="sidebar-title"><span><strong>Urban &amp; Geospatial Analysis</strong><br>Informed by architectural history and experience in urban redevelopment.</span></p>
    <div class="primary-navigation">
      <a class="primary-nav-link" href="${prefix}index.html">Home</a>
      <div id="sidebar-project-groups"></div>
      <a class="primary-nav-link" href="${prefix}about.html">About</a>
    </div>
    <div class="contacts-group">${contactLinks}</div>
  </div>
`);
// Reuse the original JL category, project-name and inline-expansion components.
function makeSidebarMenuCollapsible(project) {
  const panel = document.createElement('div');
  panel.className = 'sidebar-menu-collapsible';
  panel.id = 'sidebar-project-' + project.id;
  panel.hidden = true;
  if (project.description) {
    const description = document.createElement('div');
    description.className = 'project-description small-text';
    description.textContent = project.description;
    panel.append(description);
  }
  const metadata = [...(project.tags || []), project.format, project.role].filter(Boolean);
  if (metadata.length) {
    const meta = document.createElement('div'); meta.className = 'small-text';
    meta.textContent = metadata.join(' | '); panel.append(meta);
  }
  if (project.actions) {
    panel.append(createProjectActions(project));
  } else if (project.mainLink || project.githubLink || project.appLink || project.markdownLink) {
    panel.append(createLinkButtons(project.mainLink, project.githubLink, project.appLink, project.markdownLink));
  }
  return panel;
}
function addSidebarMenuGroup(category) {
  const group = document.createElement('section');
  group.className = 'sidebar-menu';
  const heading = document.createElement('h2'); heading.className = 'sidebar-menu-title';
  const categoryToggle = document.createElement('button');
  categoryToggle.type = 'button'; categoryToggle.className = 'sidebar-category-toggle';
  const initiallyExpanded = category.id === 'urban-spatial-analytics';
  categoryToggle.setAttribute('aria-expanded', String(initiallyExpanded));
  categoryToggle.setAttribute('aria-controls', 'sidebar-category-' + category.id);
  const arrow = document.createElement('span'); arrow.className = 'category-arrow';
  arrow.setAttribute('aria-hidden', 'true'); arrow.textContent = '\u25b8';
  const label = document.createElement('span'); label.textContent = category.name;
  categoryToggle.append(arrow, label); heading.append(categoryToggle); group.append(heading);
  const list = document.createElement('div'); list.className = 'sidebar-project-list';
  list.id = 'sidebar-category-' + category.id; list.hidden = !initiallyExpanded;
  categoryToggle.addEventListener('click', () => {
    const expand = categoryToggle.getAttribute('aria-expanded') !== 'true';
    categoryToggle.setAttribute('aria-expanded', String(expand)); list.hidden = !expand;
  });
  group.append(list);
  for (const project of visibleProjects.filter(item => item.category === category.id)) {
    const name = document.createElement('button'); name.type = 'button';
    name.className = 'sidebar-menu-item'; name.textContent = project.name;
    name.setAttribute('aria-expanded', 'false');
    name.setAttribute('aria-controls', 'sidebar-project-' + project.id);
    const panel = makeSidebarMenuCollapsible(project);
    name.addEventListener('click', () => {
      const expand = name.getAttribute('aria-expanded') !== 'true';
      // As in JL, opening a project closes the previously open description.
      content.querySelectorAll('.sidebar-menu-item').forEach(item => {
        item.setAttribute('aria-expanded', 'false'); item.classList.remove('sidebar-menu-item-selected');
        item.nextElementSibling.hidden = true;
      });
      name.setAttribute('aria-expanded', String(expand));
      name.classList.toggle('sidebar-menu-item-selected', expand); panel.hidden = !expand;
    });
    list.append(name, panel);
  }
  return group;
}
const projectGroups = content.querySelector('#sidebar-project-groups');
categories.forEach(category => projectGroups.append(addSidebarMenuGroup(category)));
sidebar.prepend(content);
const smallScreen = window.matchMedia('(max-width: 1149px)');
let open = !smallScreen.matches;
function setOpen(value) {
  open = value;
  toggle.innerHTML = open ? toggleToCloseHTML : toggleToOpenHTML;
  sidebar.classList.toggle('sidebar-hidden', !open);
  main.classList.toggle('main-full-width', smallScreen.matches || !open);
  content.inert = !open;
  toggle.setAttribute('aria-expanded', String(open));
  toggle.setAttribute('aria-label', open ? 'Collapse sidebar' : 'Open sidebar');
}
toggle.addEventListener('click', () => setOpen(!open));
if (toggle.tagName !== 'BUTTON') toggle.addEventListener('keydown', event => {
  if (event.key === 'Enter' || event.key === ' ') { event.preventDefault(); setOpen(!open); }
});
smallScreen.addEventListener('change', () => setOpen(!smallScreen.matches));
setOpen(open);
content.querySelectorAll('a').forEach(link => {
  const target = new URL(link.href);
  if (target.pathname === location.pathname && (!target.hash || target.hash === location.hash)) link.setAttribute('aria-current', 'page');
  link.addEventListener('click', () => { if (smallScreen.matches) setOpen(false); });
});
const footer = document.querySelector('footer');
if (footer) {
  // Archived JL case studies retain their original attribution.
  if (location.pathname.startsWith(prefix + 'blog-posts/')) {
    footer.innerHTML = '<span>website by Jie Li</span><span>@Philadelphia, 2023</span>';
  } else footer.textContent = 'Ming Cao';
}
