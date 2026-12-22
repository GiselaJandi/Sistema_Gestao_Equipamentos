Fluxograma do Sistema

Sistema de Gestão de Equipamentos Informáticos

O fluxograma representa, de forma simplificada, o funcionamento da aplicação.

flowchart TD
    A([Início]) --> B[Abrir aplicação]
    B --> C[Apresentar menu principal]
    C --> D{Escolher funcionalidade}
    D -->|Registar| E[Preencher dados do equipamento]
    E --> F[Guardar na base de dados]
    D -->|Consultar| G[Mostrar equipamentos]
    D -->|Pesquisar| H[Procurar equipamento]
    D -->|Editar| I[Atualizar informação]
    D -->|Eliminar| J[Eliminar registo]
    F --> C
    G --> C
    H --> C
    I --> C
    J --> C
    C --> K([Terminar])

Nota: Este fluxograma representa a estrutura geral prevista. Será ajustado caso o funcionamento final da aplicação seja diferente.
