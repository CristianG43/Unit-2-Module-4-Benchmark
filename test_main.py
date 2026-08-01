from main import WhiteNoise, logic_power_on, logic_power_off


class TestWhiteNoise:

    def setup_method(self):
        self.noise = WhiteNoise()

    def test_initial_state(self):
        assert self.noise.power == "Off"
        assert self.noise.volume == 0
        assert self.noise.sound == "Bright White"

    def test_changing_power(self):
        self.noise.change_power()
        assert self.noise.power == "On"

        self.noise.change_power()
        assert self.noise.power == "Off"

    def test_changing_sound(self):
        self.noise.change_sound()
        assert self.noise.sound == "Deep White"

        self.noise.change_sound()
        assert self.noise.sound == "Ocean Surf"

        self.noise.change_sound()
        assert self.noise.sound == "Bright White"

    def test_increase_volume(self):
        self.noise.increase_volume()
        assert self.noise.volume == 10

    def test_increase_volume_max(self):
        self.noise.volume = 95
        self.noise.increase_volume()

        assert self.noise.volume == 100


    def test_decrease_volume(self):
        self.noise.volume = 50
        self.noise.decrease_volume()

        assert self.noise.volume == 40


    def test_decrease_volume_max(self):
        self.noise.volume == 5
        self.noise.decrease_volume()

        assert self.noise.volume == 0

    def test_reset(self):
        self.noise.power = "On"
        self.noise.volume = 40
        self.noise.sound = "Ocean Surf"

        self.noise.reset()

        assert self.noise.power == "Off"
        assert self.noise.volume == 0
        assert self.noise.sound == "Bright White"

    def test_successful_valid_command(self):
        result = self.noise.is_valid_command("P")
        assert result is True

        self.noise.change_power()

        result = self.noise.is_valid_command("V+")
        assert result is True

    def test_unsuccessful_valid_command(self):
        result = self.noise.is_valid_command("V+")
        assert result is False


        self.noise.change_power()

        result = self.noise.is_valid_command("TV")
        assert result is False

    def test_successful_logic_when_power_on(self):
        self.noise.change_power()

        logic_power_on("V+", self.noise)
        assert self.noise.volume == 10

        logic_power_on("S", self.noise)
        assert self.noise.sound == "Deep White"

        logic_power_on("P", self.noise)
        assert self.noise.power == "Off"

    def test_unsuccessful_logic_when_power_on(self):
        self.noise.change_power()

        result = logic_power_on("ABC", self.noise)

        assert result == "Invalid Input."

    def test_successful_logic_when_power_off(self):
        logic_power_off("P", self.noise)

        assert self.noise.power == "On"

    def test_unsuccessful_logic_when_power_off(self):
        result = logic_power_off("V+", self.noise)

        assert result == "Invalid Input."