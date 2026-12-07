import { useEffect, useState } from 'react';

export default function App(){
  const [lotes, setLotes] = useState([]);
  const [nombreCultivo, setNombreCultivo] = useState('');
  const [area, setArea] = useState('');
  const [descripcionLote, setDescripcionLote] = useState('');
  const [cantidadSemilla, setCantidadSemilla] = useState('');

  const [estado, setEstado] = useState('Cargando los lotes...');
  const [guardando, setGuardando] = useState(false);
  const cargando = estado === 'Cargando lotes...';
  
  useEffect(() => {
    fetch ('/api/lotes')
    .then ((r) => {
      if(!r.ok) throw new Error();
      return r.json();
    })
    .then((datos) => {
      setLotes (datos);
      setEstado('');
    })
    .catch(() => {
      setEstado('No se pudieron cargar los lotes.');
    });
  }, []);

  async function agregar(evento) {
    evento.preventDefault();
    if(
      !nombreCultivo.trim() || 
      !area.trim() || 
      !descripcionLote.trim() || 
      !cantidadSemilla.trim() ||
      guardando ) return;
      setGuardando (true);
      try {
        const r = await fetch('/api/lotes', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json'},
            body : JSON.stringify ({
              nombre_cultivo: nombreCultivo, 
              area : area,
              descripcion_lote : descripcionLote,
              cantidad_semilla : Number(cantidadSemilla)
            })
        });
        if(!r.ok) throw new Error();
        const nuevo = await r.json();
        setLotes((actuales) => [...actuales, nuevo]);
        setNombreCultivo('');
        setArea('');
        setDescripcionLote('');
        setCantidadSemilla('');
        setEstado('Lote registrado correctamente');
      } catch {
        setEstado('No se pudo registrar el lote');
      } finally { setGuardando(false);}
  }
  
  async function eliminar(id) {
    try {
      const r = await fetch( `/api/lotes/${id}`, 
        { method : 'DELETE'});
        if (!r.ok) throw new Error();
        setLotes((actuales) => 
        actuales.filter((lote) => lote.id !== id));
        setEstado('Lote eliminado');
    } catch {
      setEstado('No se pudo eliminar el lote');
    }
  }
  return(
    <main>
      <h2>Registrar nuevo lote</h2>
      <form onSubmit={agregar}>
        <label>Nombre del cultivo</label>
        <input 
        value= {nombreCultivo}
        onChange={(e) => setNombreCultivo (e.target.value)}
        required ></input>
        <br></br>
        <label>Area del cultivo(m²)</label>
        <input
        value = {area}
        onChange={(e) => setArea (e.target.value)}
        ></input>
        <br></br>
        <label>Descripcion del lote</label>
        <input
        value = {descripcionLote}
        onChange = {(e) => setDescripcionLote(e.target.value)}
        required></input>
        <br></br>
        <label>Cantidad de semillas</label>
        <input
        type= "number"
        min = "1"
        value = {cantidadSemilla}
        onChange = {(e) => setCantidadSemilla(e.target.value)}
        required ></input>
        <br></br>

        <button disabled = {cargando || guardando}>
          {guardando? 'Guardando...': 'Registrar lote'}
        </button>
      </form>

      <p role = "status">{estado}</p>
      <h2>Lista de lotes registrados</h2>
      <ul>
        {lotes.map((lote) =>(
          <li key = {lote.id}>
            Nombre de cultivo: {lote.nombre_cultivo}
            <br></br>
            Area: {lote.area} 
            <br></br>
            Descripcion : {lote.descripcion_lote}
            <br></br>
            Cantidad Semillas: {lote.cantidad_semilla}
            <br></br>
            <button onClick={() => eliminar(lote.id)}>
              Eliminar
            </button>
          </li>
        ))}
      </ul>
    </main>
  );
}


