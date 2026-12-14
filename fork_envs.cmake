# Fork fdaubercy : defines propres a un module, lus dans la section [compilation] de son .cenv
# et passes par l'outil de module : idf.py -DFORK_DEFS="A=1;B=\"texte\"" ...
# Sans FORK_DEFS, rien ne change : les builds de l'amont restent identiques.
if(FORK_DEFS)
  list(APPEND FW_DEFS ${FORK_DEFS})
endif()
