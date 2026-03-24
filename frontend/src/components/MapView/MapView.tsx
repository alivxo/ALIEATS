import { useEffect } from 'react';
import { MapContainer, TileLayer, Marker, Popup, Polyline, useMap } from 'react-leaflet';
import L from 'leaflet';
import 'leaflet/dist/leaflet.css';

// Fix Leaflet default marker icons broken by bundlers
delete (L.Icon.Default.prototype as any)._getIconUrl;
L.Icon.Default.mergeOptions({
  iconRetinaUrl: 'https://unpkg.com/leaflet@1.9.4/dist/images/marker-icon-2x.png',
  iconUrl: 'https://unpkg.com/leaflet@1.9.4/dist/images/marker-icon.png',
  shadowUrl: 'https://unpkg.com/leaflet@1.9.4/dist/images/marker-shadow.png',
});

const makeEmojiIcon = (emoji: string) =>
  L.divIcon({
    html: `<div style="font-size:26px;line-height:1;filter:drop-shadow(0 2px 4px rgba(0,0,0,0.4))">${emoji}</div>`,
    className: '',
    iconSize: [32, 32],
    iconAnchor: [16, 16],
  });

const restaurantIcon = makeEmojiIcon('🍽️');
const homeIcon = makeEmojiIcon('🏠');
const driverIcon = makeEmojiIcon('🛵');

interface FitBoundsProps {
  positions: [number, number][];
}

function FitBounds({ positions }: FitBoundsProps) {
  const map = useMap();
  useEffect(() => {
    if (positions.length >= 2) {
      map.fitBounds(positions, { padding: [50, 50] });
    } else if (positions.length === 1) {
      map.setView(positions[0], 15);
    }
  }, [positions.join(',')]);
  return null;
}

interface MapViewProps {
  restaurantLat?: number;
  restaurantLng?: number;
  deliveryLat?: number;
  deliveryLng?: number;
  driverLat?: number;
  driverLng?: number;
}

export default function MapView({
  restaurantLat,
  restaurantLng,
  deliveryLat,
  deliveryLng,
  driverLat,
  driverLng,
}: MapViewProps) {
  const centerLat = driverLat ?? restaurantLat ?? deliveryLat ?? 40.7128;
  const centerLng = driverLng ?? restaurantLng ?? deliveryLng ?? -74.006;

  const positions: [number, number][] = [];
  if (restaurantLat && restaurantLng) positions.push([restaurantLat, restaurantLng]);
  if (deliveryLat && deliveryLng) positions.push([deliveryLat, deliveryLng]);

  return (
    <MapContainer
      center={[centerLat, centerLng]}
      zoom={14}
      style={{ width: '100%', height: '100%' }}
      scrollWheelZoom={false}
    >
      <TileLayer
        attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
      />

      <FitBounds positions={positions} />

      {restaurantLat && restaurantLng && (
        <Marker position={[restaurantLat, restaurantLng]} icon={restaurantIcon}>
          <Popup>Restaurant</Popup>
        </Marker>
      )}
      {deliveryLat && deliveryLng && (
        <Marker position={[deliveryLat, deliveryLng]} icon={homeIcon}>
          <Popup>Your Location</Popup>
        </Marker>
      )}
      {driverLat && driverLng && (
        <Marker position={[driverLat, driverLng]} icon={driverIcon}>
          <Popup>Driver</Popup>
        </Marker>
      )}
      {restaurantLat && restaurantLng && deliveryLat && deliveryLng && (
        <Polyline
          positions={[
            [restaurantLat, restaurantLng],
            [deliveryLat, deliveryLng],
          ]}
          pathOptions={{ color: '#9B59B6', weight: 3, opacity: 0.7, dashArray: '8 6' }}
        />
      )}
    </MapContainer>
  );
}
