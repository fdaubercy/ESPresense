#!/bin/sh
# =============================================================================
#  verifie_synchro_fork.sh : hook SessionStart, le fork est-il a jour ?
# =============================================================================
#
#  POURQUOI
#  --------
#  Le retard du fork sur ESPresense/ESPresense n'est utile qu'au moment ou l'on
#  ouvre le chantier : c'est la qu'on decide de synchroniser avant de builder.
#  Sans ce hook, `upstream/main` affiche en local date du dernier `git fetch`
#  manuel : l'information visible peut etre silencieusement fausse.
#
#  CE QU'IL FAIT, ET CE QU'IL NE FAIT PAS
#  --------------------------------------
#  Il DETECTE, il ne synchronise pas. Un hook a un timeout : un merge tue en
#  plein vol laisse un MERGE_HEAD et un index a moitie ecrit. La synchro se
#  prepare avec l'agent `diagnostic-synchro-fork` (lecture seule), puis se lance
#  a la main, dans la session, sortie sous les yeux.
#
#  DEROULE
#  -------
#    1. fetch cible de main (refspec explicite), bride a une fois par 24 h ;
#    2. calcul du retard de la branche `master` du fork sur `upstream/main` ;
#    3. fork a jour  : ne dit RIEN (pas de bruit au demarrage) ;
#       fork en retard : trois lignes + la marche a suivre.
#
#  INVARIANT : ce hook ne modifie JAMAIS l'arbre de travail (seul `git fetch`
#  ecrit, et uniquement dans refs/remotes/upstream) et ne doit JAMAIS faire
#  echouer un demarrage de session : toute erreur (hors ligne, VPN, amont
#  indisponible) est avalee et le script sort en 0.
# =============================================================================

AMONT="upstream/main"      # branche par defaut de ESPresense/ESPresense (ls-remote --symref : refs/heads/main)
LOCALE="master"            # branche du fork

DEPOT="${CLAUDE_PROJECT_DIR:-$(git rev-parse --show-toplevel 2>/dev/null)}"
[ -n "$DEPOT" ] && cd "$DEPOT" 2>/dev/null || exit 0

# Pas de remote upstream (clone frais, autre poste mal configure) : on se tait.
git remote get-url upstream >/dev/null 2>&1 || exit 0

# Horodatage du dernier fetch, range dans .git (jamais suivi : le depot est public).
GITDIR=$(git rev-parse --git-dir 2>/dev/null) || exit 0
MARQUE="$GITDIR/derniere-verif-synchro"
BRIDAGE=86400                              # 24 h en secondes

# 1. Fetch cible, bride a une fois par 24 h.
# Bride le FETCH, pas le message : entre deux fetchs, le retard est recalcule
# sur les references locales, donc l'info reste affichee a chaque session.
MAINTENANT=$(date +%s)
DERNIER=0
[ -f "$MARQUE" ] && DERNIER=$(cat "$MARQUE" 2>/dev/null || echo 0)
case "$DERNIER" in *[!0-9]*|"") DERNIER=0 ;; esac

if [ $((MAINTENANT - DERNIER)) -ge "$BRIDAGE" ]; then
    # Refspec explicite : cree upstream/main meme si le remote n'a jamais ete fetche.
    # `timeout` n'est pas garanti partout : on ne l'utilise que s'il existe.
    if command -v timeout >/dev/null 2>&1; then
        timeout 45 git fetch upstream "+refs/heads/main:refs/remotes/$AMONT" --quiet >/dev/null 2>&1
    else
        git fetch upstream "+refs/heads/main:refs/remotes/$AMONT" --quiet >/dev/null 2>&1
    fi
    [ $? -eq 0 ] && echo "$MAINTENANT" > "$MARQUE" 2>/dev/null
fi

# 2. Retard de la branche master du fork sur l'amont.
# On mesure sur `master`, PAS sur HEAD : on travaille souvent sur un chantier.
RETARD=$(git rev-list --count "$LOCALE..$AMONT" 2>/dev/null)
case "$RETARD" in *[!0-9]*|"") exit 0 ;; esac   # reference absente : silence
[ "$RETARD" -eq 0 ] && exit 0                    # a jour : aucun message

# 3. Le message.
DATE_AMONT=$(git log -1 --format=%ad --date=short "$AMONT" 2>/dev/null)
BRANCHE=$(git rev-parse --abbrev-ref HEAD 2>/dev/null)

echo "fork : $RETARD commit(s) de retard sur $AMONT (dernier amont : $DATE_AMONT)"
echo "synchro a faire a la main, sur $LOCALE propre, AVANT d'ouvrir un chantier : demander le diagnostic"
echo "(agent diagnostic-synchro-fork), puis git switch $LOCALE && git merge $AMONT"
[ "$BRANCHE" != "$LOCALE" ] && echo "  (branche courante : $BRANCHE : ne pas merger l'amont dedans)"
exit 0
