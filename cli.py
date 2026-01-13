import os
import click
from db import get_connection

DB_NAME = os.getenv("DB_NAME", "universite_dev")  # changé

@click.group()
def uni_cli():
    """University admin CLI (MySQL)."""
    pass


@uni_cli.command("add-course")
@click.argument("code")
@click.argument("label")
@click.option("--credits", default=3, show_default=True, type=int)
def add_course(code, label, credits):
    cnx = get_connection()
    cur = cnx.cursor()
    cur.execute(
        "INSERT INTO COURS (code_cours, libelle, credits) VALUES (%s, %s, %s)",
        (code, label, credits),
    )
    cnx.commit()
    click.echo(f"[{DB_NAME}] Cours ajouté: {code} - {label} ({credits} crédits)")
    cur.close()
    cnx.close()


@uni_cli.command("list-courses")
def list_courses():
    cnx = get_connection()
    cur = cnx.cursor(dictionary=True)
    cur.execute("SELECT id_cours, code_cours, libelle, credits FROM COURS ORDER BY id_cours DESC")
    rows = cur.fetchall()

    if not rows:
        click.echo("Aucun cours.")
    else:
        for r in rows:
            click.echo(f"{r['id_cours']}: {r['code_cours']} | {r['libelle']} | credits={r['credits']}")

    cur.close()
    cnx.close()


@uni_cli.command("update-course")
@click.argument("code")
@click.option("--label", default=None)
@click.option("--credits", default=None, type=int)
def update_course(code, label, credits):
    if label is None and credits is None:
        click.echo("Rien à modifier. Utilise --label et/ou --credits.")
        return

    cnx = get_connection()
    cur = cnx.cursor()

    parts = []
    vals = []
    if label is not None:
        parts.append("libelle=%s")
        vals.append(label)
    if credits is not None:
        parts.append("credits=%s")
        vals.append(credits)

    vals.append(code)
    sql = f"UPDATE COURS SET {', '.join(parts)} WHERE code_cours=%s"
    cur.execute(sql, tuple(vals))
    cnx.commit()

    click.echo(f"Cours {code} mis à jour (rows={cur.rowcount}).")
    cur.close()
    cnx.close()


@uni_cli.command("delete-course")
@click.argument("code")
def delete_course(code):
    cnx = get_connection()
    cur = cnx.cursor()
    cur.execute("DELETE FROM COURS WHERE code_cours=%s", (code,))
    cnx.commit()
    click.echo(f"Cours supprimé: {code} (rows={cur.rowcount}).")
    cur.close()
    cnx.close()


if __name__ == "__main__":
    uni_cli()


toataly diff from the other?