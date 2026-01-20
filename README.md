graph TD
    %% --- Styles Definitions ---
    classDef blueHeader fill:#b3cde0,stroke:#6497b1,stroke-width:2px,color:#000,rx:5,ry:5;
    classDef greenAgent fill:#c7e9c0,stroke:#74c476,stroke-width:2px,color:#000,rx:10,ry:10;
    classDef orangeAgent fill:#fddbc7,stroke:#f4a582,stroke-width:2px,color:#000,rx:10,ry:10;
    classDef actionBox fill:#ffffff,stroke:#666,stroke-width:1px,color:#000,rx:5,ry:5;
    classDef decision fill:#fff7bc,stroke:#d9c023,stroke-width:2px,color:#000,shape:diamond;
    classDef toolIcon fill:#beaed4,stroke:#7f6fa3,stroke-width:2px,color:#000,rx:5,ry:5;
    classDef db fill:#4a86e8,stroke:#2b5c9e,stroke-width:2px,color:#fff,shape:cylinder;

    UserInput("User Input<br/><span style='font-size:smaller'>Component, Area, Time, Language</span>"):::blueHeader

    %% --- The Researcher Agent ---
    subgraph ResearcherAgentBox ["The Researcher Agent"]
        direction TB
        SmartSearch(Smart Initial Search):::actionBox
        
        %% Tool Selection
        subgraph DiscoveryTools [Discovery Tools]
            direction LR
            Tool_YTSearch(Tool: search_youtube_videos):::toolIcon
            Tool_XSearch(Tool: search_x_posts):::toolIcon
        end
        
        SemanticCheck{"Are results<br/>relevant?"}:::decision
        RefineQuery(Refine Search Query):::actionBox

        SmartSearch --> Tool_YTSearch & Tool_XSearch
        Tool_YTSearch & Tool_XSearch --> SemanticCheck
        SemanticCheck -- NO --> RefineQuery
        RefineQuery --> SmartSearch
    end

    %% --- The Curator Agent ---
    subgraph CuratorAgentBox ["The Curator Agent"]
        direction TB
        ContentAnalysis(Content Analysis &<br/>Context Setting):::actionBox
        
        %% External Link Logic
        LinkCheck{"External Links?"}:::decision
        Tool_Docling(Tool: scrape_external_link):::toolIcon
        
        %% Interaction Logic Split
        SourceCheck{"Source Type?"}:::decision
        Tool_YTComm(Tool: fetch_youtube_comments):::toolIcon
        
        MetricsCheck{"High Engagement?"}:::decision
        Tool_XReplies(Tool: fetch_x_replies):::toolIcon
        SkipX(Skip Replies):::actionBox

        %% Connections
        ContentAnalysis --> LinkCheck
        LinkCheck -- YES --> Tool_Docling
        LinkCheck -- NO --> SourceCheck
        Tool_Docling --> SourceCheck
        
        %% Branching for Interactions
        SourceCheck -- YouTube --> Tool_YTComm
        SourceCheck -- X (Twitter) --> MetricsCheck
        
        MetricsCheck -- YES --> Tool_XReplies
        MetricsCheck -- NO --> SkipX
    end

    %% --- Final Output ---
    Filter{"Interaction Filtering<br/>(Spam/Bot Filter)"}:::decision
    FinalDB[("Final Database<br/>(Clean & Rich Data Storage)")]:::db

    %% --- Main Flow Connections ---
    UserInput --> SmartSearch
    SemanticCheck -- YES --> ContentAnalysis
    Tool_YTComm --> Filter
    Tool_XReplies --> Filter
    SkipX --> Filter
    Filter -- PASS --> FinalDB

    %% --- Styling Subgraphs ---
    style ResearcherAgentBox fill:#d9f0d3,stroke:#74c476,stroke-width:3px,rx:15,ry:15,color:#000
    style CuratorAgentBox fill:#fee0d2,stroke:#f4a582,stroke-width:3px,rx:15,ry:15,color:#000
    style DiscoveryTools fill:none,stroke:none,color:#000