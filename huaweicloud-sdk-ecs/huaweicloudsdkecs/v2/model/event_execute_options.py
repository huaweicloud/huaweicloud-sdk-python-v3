# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class EventExecuteOptions:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'host_id': 'str',
        'device': 'str',
        'wwn': 'str',
        'serial_number': 'str',
        'resize_target_flavor_id': 'str',
        'executor': 'str',
        'user_visible': 'bool'
    }

    attribute_map = {
        'host_id': 'host_id',
        'device': 'device',
        'wwn': 'wwn',
        'serial_number': 'serial_number',
        'resize_target_flavor_id': 'resize_target_flavor_id',
        'executor': 'executor',
        'user_visible': 'user_visible'
    }

    def __init__(self, host_id=None, device=None, wwn=None, serial_number=None, resize_target_flavor_id=None, executor=None, user_visible=None):
        r"""EventExecuteOptions

        The model defined in huaweicloud sdk

        :param host_id: 宿主机ID
        :type host_id: str
        :param device: 本地盘设备名
        :type device: str
        :param wwn: 本地盘挂载唯一标识
        :type wwn: str
        :param serial_number: 本地盘序列号
        :type serial_number: str
        :param resize_target_flavor_id: flavorID
        :type resize_target_flavor_id: str
        :param executor: 
        :type executor: str
        :param user_visible: 
        :type user_visible: bool
        """
        
        

        self._host_id = None
        self._device = None
        self._wwn = None
        self._serial_number = None
        self._resize_target_flavor_id = None
        self._executor = None
        self._user_visible = None
        self.discriminator = None

        if host_id is not None:
            self.host_id = host_id
        if device is not None:
            self.device = device
        if wwn is not None:
            self.wwn = wwn
        if serial_number is not None:
            self.serial_number = serial_number
        if resize_target_flavor_id is not None:
            self.resize_target_flavor_id = resize_target_flavor_id
        if executor is not None:
            self.executor = executor
        if user_visible is not None:
            self.user_visible = user_visible

    @property
    def host_id(self):
        r"""Gets the host_id of this EventExecuteOptions.

        宿主机ID

        :return: The host_id of this EventExecuteOptions.
        :rtype: str
        """
        return self._host_id

    @host_id.setter
    def host_id(self, host_id):
        r"""Sets the host_id of this EventExecuteOptions.

        宿主机ID

        :param host_id: The host_id of this EventExecuteOptions.
        :type host_id: str
        """
        self._host_id = host_id

    @property
    def device(self):
        r"""Gets the device of this EventExecuteOptions.

        本地盘设备名

        :return: The device of this EventExecuteOptions.
        :rtype: str
        """
        return self._device

    @device.setter
    def device(self, device):
        r"""Sets the device of this EventExecuteOptions.

        本地盘设备名

        :param device: The device of this EventExecuteOptions.
        :type device: str
        """
        self._device = device

    @property
    def wwn(self):
        r"""Gets the wwn of this EventExecuteOptions.

        本地盘挂载唯一标识

        :return: The wwn of this EventExecuteOptions.
        :rtype: str
        """
        return self._wwn

    @wwn.setter
    def wwn(self, wwn):
        r"""Sets the wwn of this EventExecuteOptions.

        本地盘挂载唯一标识

        :param wwn: The wwn of this EventExecuteOptions.
        :type wwn: str
        """
        self._wwn = wwn

    @property
    def serial_number(self):
        r"""Gets the serial_number of this EventExecuteOptions.

        本地盘序列号

        :return: The serial_number of this EventExecuteOptions.
        :rtype: str
        """
        return self._serial_number

    @serial_number.setter
    def serial_number(self, serial_number):
        r"""Sets the serial_number of this EventExecuteOptions.

        本地盘序列号

        :param serial_number: The serial_number of this EventExecuteOptions.
        :type serial_number: str
        """
        self._serial_number = serial_number

    @property
    def resize_target_flavor_id(self):
        r"""Gets the resize_target_flavor_id of this EventExecuteOptions.

        flavorID

        :return: The resize_target_flavor_id of this EventExecuteOptions.
        :rtype: str
        """
        return self._resize_target_flavor_id

    @resize_target_flavor_id.setter
    def resize_target_flavor_id(self, resize_target_flavor_id):
        r"""Sets the resize_target_flavor_id of this EventExecuteOptions.

        flavorID

        :param resize_target_flavor_id: The resize_target_flavor_id of this EventExecuteOptions.
        :type resize_target_flavor_id: str
        """
        self._resize_target_flavor_id = resize_target_flavor_id

    @property
    def executor(self):
        r"""Gets the executor of this EventExecuteOptions.

        :return: The executor of this EventExecuteOptions.
        :rtype: str
        """
        return self._executor

    @executor.setter
    def executor(self, executor):
        r"""Sets the executor of this EventExecuteOptions.

        :param executor: The executor of this EventExecuteOptions.
        :type executor: str
        """
        self._executor = executor

    @property
    def user_visible(self):
        r"""Gets the user_visible of this EventExecuteOptions.

        :return: The user_visible of this EventExecuteOptions.
        :rtype: bool
        """
        return self._user_visible

    @user_visible.setter
    def user_visible(self, user_visible):
        r"""Sets the user_visible of this EventExecuteOptions.

        :param user_visible: The user_visible of this EventExecuteOptions.
        :type user_visible: bool
        """
        self._user_visible = user_visible

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, EventExecuteOptions):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
