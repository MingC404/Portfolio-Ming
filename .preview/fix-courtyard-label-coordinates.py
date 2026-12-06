from pathlib import Path
p=Path('.preview/prepare-courtyard-images.py');s=p.read_text(encoding='utf-8-sig')
s=s.replace("# Six captions retain the original two-row hierarchy and diagram positions.","# Clear only caption strips in the source; retain all diagram strokes.\nlabel(planning,(35,227,445,249),[],11)\nlabel(planning,(35,325,445,354),[],11)\n# Six captions retain the original two-row hierarchy and diagram positions.")
s=s.replace("((188,229,335,247),'Staggered courtyards')","((173,229,335,247),'Staggered courtyards')").replace("((344,229,437,247),'Building massing')","((335,229,444,247),'Building massing')").replace("((188,331,335,349),'Historic water street')","((173,328,335,349),'Historic water street')").replace("((344,331,438,349),'Water network')","((335,328,444,349),'Water network')").replace("((42,331,179,349),'Open garden pool')","((42,328,169,349),'Open garden pool')")
s=s.replace("((137,366,211,379),'Typical floor 1:300'),",'').replace("'Roof plan 1:300'","'Top floor 1:300'")
s=s.replace("((347,303,425,316),'South elevation 1:300')","((343,332,425,344),'South elevation 1:300')")
s=s.replace("((1080,152,1182,165)","((1055,152,1182,166)").replace("((1080,211,1182,224)","((1055,216,1182,230)").replace("((1080,275,1182,288)","((1055,276,1182,290)").replace("((1080,333,1182,346)","((1055,340,1182,354)")
s=s.replace("for name,box in [('cluster-a-web.png'", "label(clusters,(72,360,94,433),[],6.5)\nfor name,box in [('cluster-a-web.png'")
p.write_text(s,encoding='utf8')
