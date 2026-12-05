// Pacific-centered longitudes keep Asia and the northeastern US in one view.
const places = [
  ['North China Oilfield', 116.10, 38.72, 'I was born here.'],
  ['Beijing, China', 116.40, 39.90, 'I interned with <a href="https://www.icomoschina.org.cn/">ICOMOS China</a> in Beijing.'],
  ['Nanjing, China', 118.80, 32.06, 'I studied architecture and art history at <a href="https://www.seu.edu.cn/english/">Southeast University</a>.'],
  ['Guangzhou, China', 113.26, 23.13, 'I worked at <a href="https://www.yuexiu.com/">Yuexiu Group</a> as a project manager, developer, and design coordinator.'],
  ['Bhaktapur, Nepal', 85.43, 27.67, 'I spent a month here for my thesis, studying living heritage and how sacred places shape daily life.'],
  ['Philadelphia, PA', -75.16, 39.95, 'In Penn’s <a href="https://www.design.upenn.edu/urban-spatial-analytics">MUSA program</a>, I learned to analyze and map data.'],
  ['New York Harbor, NY', -74.04, 40.67, 'I analyzed <a href="https://www.ferry.nyc/">NYC Ferry</a> data and helped forecast delays for <a href="https://edc.nyc/">NYCEDC</a>.'],
];
export const cities = { type: 'FeatureCollection', features: places.map(([name,lng,lat,description]) => ({type:'Feature',properties:{name,description},geometry:{type:'Point',coordinates:[lng > 0 ? lng-360 : lng,lat]}})) };

// Desktop popup defaults must not change merely because browser zoom reduces height.
function useDesktopMapView(map) {
  return window.matchMedia('(min-width: 1150px)').matches || map.getSize().x >= 900;
}

// Frame the actual seven coordinates with equal margins. A lower latitude center
// puts the northern sites above the central text rather than halfway down the map.
function fitJourney(map) {
  const positions = cities.features.map(feature => feature.geometry.coordinates.slice().reverse());
  const bounds = L.latLngBounds(positions);
  const zoom = map.getBoundsZoom(bounds, false, L.point(useDesktopMapView(map) ? 300 : 100, 130)) + 0.1;
  const center = bounds.getCenter();
  center.lat = map.getSize().x <= 360 ? -25 : map.getSize().x <= 530 ? -8 : 15;
  map.setView(center, zoom, { animate: false });
  // Leave room for anchored initial popups, without moving geographic points.
  if (useDesktopMapView(map)) {
    const intro = document.querySelector('.title-main').getBoundingClientRect();
    const panel = map.getContainer().getBoundingClientRect();
    const guangzhou = map.latLngToContainerPoint(cities.features[3].geometry.coordinates.slice().reverse());
    const harbor = map.latLngToContainerPoint(cities.features[6].geometry.coordinates.slice().reverse());
    const shift = Math.max(0, guangzhou.x + 120 + 16 - (intro.left - panel.left), harbor.x + 24 + 120 + 16 - map.getSize().x);
    if (shift) map.panBy([shift, 0], { animate: false });
  }
}
function initMapOnLoad() {
  const map = L.map('map', { zoomControl: false, minZoom: 0, maxZoom: 10, zoomSnap: 0.1, scrollWheelZoom: false });
  L.control.zoom({ position: 'topright' }).addTo(map);
  map.attributionControl.addAttribution('<a href="https://www.naturalearthdata.com/about/terms-of-use/">Natural Earth</a> (public domain)');
  fitJourney(map);
  fetch('assets/map/land.geojson').then(response => {
    if (!response.ok) throw Error('Local basemap unavailable');
    return response.json();
  }).then(data => {
    for (const offset of [-360, 0]) L.geoJSON(data, {
      interactive: false,
      coordsToLatLng: coordinates => L.latLng(coordinates[1], coordinates[0] + offset),
      style: { color: '#C7AC95', weight: 0.7, fillColor: '#E0D0BA', fillOpacity: 1 },
    }).addTo(map);
  }).catch(error => { console.error(error); });
  // Keep simplified internal borders above land fill and below markers/popups.
  map.createPane('countryBorders');
  map.getPane('countryBorders').style.zIndex = 410;
  map.getPane('countryBorders').style.pointerEvents = 'none';
  fetch('assets/map/country-borders.geojson').then(response => {
    if (!response.ok) throw Error('Local country borders unavailable');
    return response.json();
  }).then(data => {
    for (const offset of [-360, 0]) L.geoJSON(data, {
      pane: 'countryBorders', interactive: false,
      coordsToLatLng: coordinates => L.latLng(coordinates[1], coordinates[0] + offset),
      style: { className: 'country-boundary', color: '#B9A48F', weight: 0.5, opacity: 0.5 },
    }).addTo(map);
  }).catch(error => { console.error(error); });
  const markers = cities.features.map(feature => {
    const [lng, lat] = feature.geometry.coordinates;
    const marker = L.marker([lat, lng], {
      title: feature.properties.name, alt: feature.properties.name,
      icon: L.divIcon({ className: 'place-marker', html: '<span></span>', iconSize: [44, 44], iconAnchor: [22, 22] }),
    }).addTo(map);
    marker.originalLatLng = L.latLng(lat, lng);
    marker.displayOffset = L.point(0, 0);
    return marker;
  });
  // Only overlapping 16px circles need separation. Pick the shortest whole-pixel
  // displacement; do not move points merely to accommodate text or large hit boxes.
  const candidates = [];
  for (let x = -24; x <= 24; x++) for (let y = -24; y <= 24; y++) candidates.push(L.point(x, y));
  candidates.sort((a, b) => a.x * a.x + a.y * a.y - b.x * b.x - b.y * b.y);
  function positionMarkers() {
    const placed = [];
    markers.forEach(marker => {
      const origin = map.latLngToContainerPoint(marker.getLatLng());
      let offset = L.point(0, 0);
      if (placed.some(other => other.distanceTo(origin) < 16)) {
        offset = candidates.find(candidate => placed.every(other => other.distanceTo(origin.add(candidate)) >= 18)) || offset;
      }
      placed.push(origin.add(offset));
      if (!marker.displayOffset.equals(offset)) {
        marker.displayOffset = offset;
        marker.setIcon(L.divIcon({ className: 'place-marker', html: '<span></span>', iconSize: [44, 44], iconAnchor: [22 - offset.x, 22 - offset.y], popupAnchor: [offset.x, offset.y] }));
      }
    });
  }
  let userSelectedPlace = false;
  markers.forEach((marker, index) => {
    // Register before Leaflet's native click handler. Its normal bindPopup handler
    // then opens this point, including when it was one of the initial three.
    marker.on('click', () => {
      userSelectedPlace = true;
      markers.forEach(other => other.closePopup());
      const popup = marker.getPopup();
      popup.options.autoClose = true; popup.options.autoPan = true;
      popup.options.offset = L.point(0, 2);
      popup.getElement()?.classList.remove('journey-popup-below', 'journey-popup-right');
    });
    marker.bindPopup(
      '<div class="section-title">' + cities.features[index].properties.name + '</div><div class="regular-text">' + cities.features[index].properties.description + '</div>',
      { autoClose: false, closeOnClick: true, autoPan: false, offset: [0, 2], minWidth: 200, maxWidth: 220, maxHeight: Math.max(180, map.getSize().y - 120) },
    );
  });
  map.on('popupopen', event => {
    // The oilfield's window sits to its right so its arrow does not cover Beijing.
    if (event.popup === markers[0].getPopup()) {
      const popup = event.popup, element = popup.getElement();
      element.classList.add('journey-popup-right');
      const rect = element.getBoundingClientRect();
      popup.options.offset = L.point(rect.width / 2 + 19, rect.height / 2 + 20);
      popup.update();
    }
    // Initial Guangzhou/harbor windows sit below their circles, with tips
    // meeting the lower circle edge and no sideways offset.
    if (!userSelectedPlace && [markers[3].getPopup(), markers[6].getPopup()].includes(event.popup)) {
      const popup = event.popup, element = popup.getElement();
      element.classList.add('journey-popup-below');
      popup.options.offset = L.point(0, element.getBoundingClientRect().height + 39);
      popup.update();
    }
  });
  map.on('zoomend moveend', positionMarkers);
  map.refreshJourney = () => {
    const selected = userSelectedPlace ? markers.find(marker => marker.isPopupOpen()) : null;
    markers.forEach(marker => marker.closePopup());
    map.invalidateSize(); fitJourney(map); positionMarkers();
    if (userSelectedPlace) {
      if (selected) selected.openPopup();
      return;
    }
    const defaults = useDesktopMapView(map) ? [0, 3, 6] : map.getSize().x >= 600 ? [0] : [];
    defaults.forEach(index => markers[index].openPopup());
  };
  positionMarkers();
  document.fonts.ready.then(() => map.refreshJourney());
  return map;
}
function adjustMapOnViewportResize(map) {
  let timer;
  new ResizeObserver(() => {
    clearTimeout(timer);
    timer = setTimeout(() => map.refreshJourney(), 150);
  }).observe(map.getContainer());
}
export { initMapOnLoad, adjustMapOnViewportResize };
