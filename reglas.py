"""Revisión de un inventario escrito por el usuario."""


def evaluar(nombre, regla, valor, consejo):
    if valor is None:
        estado = "unknown"
        consejo = "Falta el dato en el inventario."
    elif valor:
        estado = "pass"
        consejo = ""
    else:
        estado = "review"

    return {"resource": nombre, "rule": regla, "state": estado, "next_step": consejo}


def revisar(recurso):
    nombre = recurso.name
    if recurso.kind == "bucket":
        return [
            evaluar(nombre, "S3-01", recurso.public_block,
                    "Revisa el bloqueo de acceso público antes de compartir archivos."),
            evaluar(nombre, "S3-02", recurso.versioning,
                    "Decide si necesitas recuperar versiones anteriores."),
        ]

    # Una cuenta sin consola queda fuera de esta regla de MFA.
    if recurso.console is False:
        return []

    mfa = recurso.mfa if recurso.console else None
    return [evaluar(nombre, "IAM-01", mfa, "Comprueba el segundo factor de la cuenta.")]
