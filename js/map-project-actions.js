import { projects } from './project-list.js';
import { createProjectActions } from './project-actions.js';

const header = document.querySelector('.title-block[data-project]');
const project = projects.find(item => item.id === header.dataset.project);
header.append(createProjectActions(project));
