import os


def child_env(label):
    label = label.strip()

    if not label:
        raise ValueError("Метка не может быть пустой")

    env = os.environ.copy()
    env["PEDAL_JOB"] = label
    env.pop("PEDAL_DRAFT", None)

    return env


if __name__ == "__main__":
    os.environ["PEDAL_DRAFT"] = "1"

    env = child_env(" night ")
    second_env = child_env(" night ")

    print(env["PEDAL_JOB"])
    print("PEDAL_DRAFT" in env)
    print(os.environ["PEDAL_DRAFT"])
    print(env is not second_env)