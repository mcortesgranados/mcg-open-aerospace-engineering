# Glossary — EN / ES

> Status: draft · Class: `ORIGINAL` · Verified: 2026-11-28
> Terminology is **normative for this repository**: pages must use these Spanish terms for consistency. New terms are added in the same PR that introduces them.

Legend: **EN** = English term · **ES** = preferred Spanish term · definition is language-neutral and unit-aware.

## A — Vehicle and propulsion

| EN | ES | Definition |
| --- | --- | --- |
| Thrust | Empuje | Force produced by expelling mass; SI unit N (kN for launch vehicles). |
| Specific impulse (Isp) | Impulso específico | Impulse per unit weight of propellant; s (by weight) or m/s (effective exhaust velocity). |
| Propellant | Propergol | The combination of fuel and oxidizer consumed by a rocket engine. |
| Oxidizer | Oxidante | Substance that supplies oxygen for combustion. |
| Chamber pressure | Presión en cámara | Pressure inside the combustion chamber; a primary performance and structural driver. |
| Nozzle | Tobera | Duct that expands combustion gases to produce thrust. |
| Expansion ratio | Relación de expansión | Nozzle exit area divided by throat area. |
| Gimbal | Cardán (gimbal) | Actuated mount that tilts a thrust chamber to vector thrust. |
| Stage | Etapa | A self-contained propulsion and structure unit discarded when expended. |
| Staging | Separación de etapas | Event and mechanism by which an expended stage separates. |
| Payload fairing | Carenado (cofia) | Protective nose structure jettisoned after the aerodynamic phase. |
| Payload | Carga útil | The spacecraft or cargo the launcher carries. |
| Thrust-to-weight ratio | Relación empuje-peso | Thrust divided by weight; dimensionless. |
| Mass ratio | Relación de masas | Initial mass divided by final mass; drives delta-v via the rocket equation. |
| Reusability | Reutilización | Recovery and reflight of hardware; implies refurbishment and inspection cycles. |
| Booster / first stage | Propulsor / primera etapa | The stage that provides initial ascent thrust. |

## B — Orbital mechanics

| EN | ES | Definition |
| --- | --- | --- |
| Orbit | Órbita | Trajectory of a body under gravitational influence. |
| Apogee / perigee | Apogeo / perigeo | Farthest and nearest points of an Earth orbit. |
| Apoapsis / periapsis | Apoastro / periastro | Generic farthest and nearest points for any central body. |
| Inclination | Inclinación | Angle between orbital plane and the equatorial plane; degrees. |
| Eccentricity | Excentricidad | Shape parameter of a conic orbit; 0 = circular. |
| Semi-major axis | Semieje mayor | Half the longest diameter of the orbit; defines orbital period. |
| True anomaly | Anomalía verdadera | Angle from periapsis to the body's current position. |
| Mean anomaly | Anomalía media | Time-proportional angle used in Kepler's equation. |
| Argument of perigee | Argumento del perigeo | Angle from the ascending node to periapsis in the orbital plane. |
| Right ascension of the ascending node (RAAN) | Ascensión recta del nodo ascendente | Angle locating the orbital plane about the polar axis. |
| Orbital plane | Plano orbital | Plane containing the orbit; defined by inclination and RAAN. |
| Delta-v | Delta-v (incremento de velocidad) | Scalar magnitude of velocity change required for a maneuver; m/s. |
| Specific orbital energy | Energía orbital específica | Energy per unit mass; determines whether an orbit is bound. |
| Transfer orbit | Órbita de transferencia | Intermediate orbit connecting two operational orbits. |
| Hohmann transfer | Transferencia de Hohmann | Two-impulse transfer between coplanar circular orbits. |
| Rendezvous | Encuentro (rendezvous) | Bringing two spacecraft to the same position and velocity. |
| Docking | Atraque | Physical connection of two spacecraft under their own control. |
| State vector | Vector de estado | Position and velocity at a given epoch. |
| Ephemeris | Efemérides | Tabulated or computed positions over time. |
| Propagation | Propagación | Computing future state from an initial state and a force model. |
| Perturbation | Perturbación | Deviation from ideal two-body motion (e.g., non-spherical gravity, drag, third bodies). |
| J2 | J2 | Dominant zonal harmonic of Earth's gravity field; drives node regression. |
| Atmospheric drag | Resistencia aerodinámica | Non-conservative force from residual atmosphere; dominant in LEO decay. |
| Ballistic coefficient | Coeficiente balístico | Mass divided by drag area coefficient; governs drag sensitivity. |
| Two-line element set (TLE) | Conjunto de elementos en dos líneas (TLE) | Legacy fixed-width element format; **cannot represent 6-digit catalog numbers**. |
| GP data | Datos GP (elementos generales de perturbación) | Modern element-set distribution format (CSV/JSON) replacing TLE for new objects. |
| Ground track | Traza terrestre | Projection of a satellite's path onto Earth's surface. |
| Orbital shell | Capa orbital | Altitude/inclination band occupied by a group of satellites. |
| Constellation | Constelación | Coordinated set of satellites providing coverage or capacity. |

## C — Flight mechanics and environment

| EN | ES | Definition |
| --- | --- | --- |
| Dynamic pressure | Presión dinámica | ½ρv²; structural and aerodynamic load indicator. |
| Max-Q | Max-Q (presión dinámica máxima) | Point of maximum dynamic pressure during ascent. |
| Reentry | Reentrada | Controlled or uncontrolled return through an atmosphere. |
| Thermal protection system (TPS) | Sistema de protección térmica | Materials and structures that limit heat ingress. |
| Ablative | Ablativo | Material that removes heat by controlled mass loss. |
| Cryogenic | Criogénico | Relating to liquefied gases at very low temperature. |
| Boil-off | Evaporación (boil-off) | Propellant loss from heat leak into cryogenic tanks. |
| Structural margin | Margen estructural | Excess capability above the required load. |
| Factor of safety | Factor de seguridad | Ratio of allowable to expected load. |
| Fatigue | Fatiga | Damage accumulation under cyclic loading. |
| Fracture control | Control de fractura | Design and inspection discipline preventing crack-driven failure. |

## D — Avionics, control and communications

| EN | ES | Definition |
| --- | --- | --- |
| Avionics | Aviónica | Electronic systems for control, navigation, communication and data handling. |
| Attitude | Actitud | Orientation of a vehicle relative to a reference frame. |
| ADCS | ADCS (determinación y control de actitud) | Subsystem that determines and controls orientation. |
| Reaction wheel | Rueda de reacción | Momentum-exchange actuator for fine attitude control. |
| Star tracker | Seguidor de estrellas | Optical sensor determining attitude from star patterns. |
| Inertial measurement unit (IMU) | Unidad de medida inercial (IMU) | Accelerometer/gyroscope assembly providing inertial state rates. |
| GNC | GNC (guiado, navegación y control) | Guidance, navigation and control discipline. |
| Telemetry | Telemetría | Measurement data transmitted from vehicle to ground. |
| Telecommand | Telecomando | Command transmitted from ground to vehicle. |
| Ground station | Estación terrena | Facility with antennas and equipment for space-ground links. |
| Ground segment | Segmento terreno | All ground-based systems supporting a mission. |
| Link budget | Presupuesto de enlace | Accounting of gains and losses determining link margin. |
| EIRP | PIRE (potencia isotrópica radiada equivalente) | Transmit power plus antenna gain referenced to an isotropic radiator. |
| Free-space path loss | Pérdida de trayecto en espacio libre | Spreading loss as a function of distance and frequency. |
| Inter-satellite link | Enlace intersatelital | Direct communication between satellites. |
| Modulation | Modulación | Encoding information onto a carrier. |

## E — Reliability, data and AI

| EN | ES | Definition |
| --- | --- | --- |
| FMEA | AMEF (análisis de modos de fallo y efectos) | Systematic failure-mode identification and severity assessment. |
| Fault tree analysis | Análisis de árbol de fallos | Top-down logical decomposition of a failure event. |
| Redundancy | Redundancia | Duplication of function to tolerate failure. |
| Single point of failure | Punto único de fallo | Component whose failure defeats the system. |
| Anomaly detection | Detección de anomalías | Identifying observations inconsistent with expected behavior. |
| False alarm rate | Tasa de falsas alarmas | Fraction of normal observations flagged as anomalous at a given threshold. |
| Detection delay | Retardo de detección | Time between fault onset and detection. |
| Remaining useful life (RUL) | Vida útil remanente (RUL) | Estimated operating time before failure. |
| Digital twin | Gemelo digital | Model kept synchronized with a physical or simulated asset. |
| 6-DOF | 6 grados de libertad (6-DOF) | Three translational plus three rotational degrees of freedom. |
| Model card | Ficha de modelo | Documented intended use, data, metrics and limits of a model. |
| Dataset card | Ficha de conjunto de datos | Documented origin, composition, license and limits of a dataset. |
| Provenance | Procedencia | Recorded origin, retrieval time and chain of custody of data. |
| Rate limit | Límite de tasa | Maximum request rate permitted by a provider. |
| Open source | Código abierto | Software whose license grants rights to use, study, modify and redistribute. |

## F — Repository-specific terms

| EN | ES | Definition |
| --- | --- | --- |
| Source class | Clase de fuente | One of `OFFICIAL`, `OSS`, `DOCS`, `DATA`, `COMMUNITY`, `ORIGINAL`. |
| Verification date | Fecha de verificación | Date on which a URL was actually requested and confirmed. |
| Fidelity declaration | Declaración de fidelidad | Mandatory block stating assumptions, regime and limits of a model. |
| Schema contract | Contrato de esquema | Versioned JSON structure that services exchange. |
| Reference vector | Vector de referencia | Known-good state used to validate a propagator. |
| Fixture | Fixture (dato de prueba) | Recorded or synthetic input committed for deterministic tests. |

## Maintenance

- Terms are added alphabetically within their group.
- A term introduced in any page must appear here before the page is considered complete.
- Conflicting translations are resolved here, not in individual pages.
