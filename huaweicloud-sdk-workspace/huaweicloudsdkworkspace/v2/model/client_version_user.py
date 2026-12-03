# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ClientVersionUser:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'user_name': 'str',
        'client_version': 'str',
        'domain': 'str',
        'os_type': 'str',
        'client_ip': 'str',
        'client_mac': 'str',
        'last_login_time': 'str'
    }

    attribute_map = {
        'user_name': 'user_name',
        'client_version': 'client_version',
        'domain': 'domain',
        'os_type': 'os_type',
        'client_ip': 'client_ip',
        'client_mac': 'client_mac',
        'last_login_time': 'last_login_time'
    }

    def __init__(self, user_name=None, client_version=None, domain=None, os_type=None, client_ip=None, client_mac=None, last_login_time=None):
        r"""ClientVersionUser

        The model defined in huaweicloud sdk

        :param user_name: 用户名。
        :type user_name: str
        :param client_version: 客户端版本号。
        :type client_version: str
        :param domain: 用户域名（@后面的部分）。
        :type domain: str
        :param os_type: 操作系统类型（Linux/Windows/Android/Mac）。
        :type os_type: str
        :param client_ip: 终端IP。
        :type client_ip: str
        :param client_mac: 终端MAC地址。
        :type client_mac: str
        :param last_login_time: 最近登录时间（UTC ISO 8601格式）。
        :type last_login_time: str
        """
        
        

        self._user_name = None
        self._client_version = None
        self._domain = None
        self._os_type = None
        self._client_ip = None
        self._client_mac = None
        self._last_login_time = None
        self.discriminator = None

        if user_name is not None:
            self.user_name = user_name
        if client_version is not None:
            self.client_version = client_version
        if domain is not None:
            self.domain = domain
        if os_type is not None:
            self.os_type = os_type
        if client_ip is not None:
            self.client_ip = client_ip
        if client_mac is not None:
            self.client_mac = client_mac
        if last_login_time is not None:
            self.last_login_time = last_login_time

    @property
    def user_name(self):
        r"""Gets the user_name of this ClientVersionUser.

        用户名。

        :return: The user_name of this ClientVersionUser.
        :rtype: str
        """
        return self._user_name

    @user_name.setter
    def user_name(self, user_name):
        r"""Sets the user_name of this ClientVersionUser.

        用户名。

        :param user_name: The user_name of this ClientVersionUser.
        :type user_name: str
        """
        self._user_name = user_name

    @property
    def client_version(self):
        r"""Gets the client_version of this ClientVersionUser.

        客户端版本号。

        :return: The client_version of this ClientVersionUser.
        :rtype: str
        """
        return self._client_version

    @client_version.setter
    def client_version(self, client_version):
        r"""Sets the client_version of this ClientVersionUser.

        客户端版本号。

        :param client_version: The client_version of this ClientVersionUser.
        :type client_version: str
        """
        self._client_version = client_version

    @property
    def domain(self):
        r"""Gets the domain of this ClientVersionUser.

        用户域名（@后面的部分）。

        :return: The domain of this ClientVersionUser.
        :rtype: str
        """
        return self._domain

    @domain.setter
    def domain(self, domain):
        r"""Sets the domain of this ClientVersionUser.

        用户域名（@后面的部分）。

        :param domain: The domain of this ClientVersionUser.
        :type domain: str
        """
        self._domain = domain

    @property
    def os_type(self):
        r"""Gets the os_type of this ClientVersionUser.

        操作系统类型（Linux/Windows/Android/Mac）。

        :return: The os_type of this ClientVersionUser.
        :rtype: str
        """
        return self._os_type

    @os_type.setter
    def os_type(self, os_type):
        r"""Sets the os_type of this ClientVersionUser.

        操作系统类型（Linux/Windows/Android/Mac）。

        :param os_type: The os_type of this ClientVersionUser.
        :type os_type: str
        """
        self._os_type = os_type

    @property
    def client_ip(self):
        r"""Gets the client_ip of this ClientVersionUser.

        终端IP。

        :return: The client_ip of this ClientVersionUser.
        :rtype: str
        """
        return self._client_ip

    @client_ip.setter
    def client_ip(self, client_ip):
        r"""Sets the client_ip of this ClientVersionUser.

        终端IP。

        :param client_ip: The client_ip of this ClientVersionUser.
        :type client_ip: str
        """
        self._client_ip = client_ip

    @property
    def client_mac(self):
        r"""Gets the client_mac of this ClientVersionUser.

        终端MAC地址。

        :return: The client_mac of this ClientVersionUser.
        :rtype: str
        """
        return self._client_mac

    @client_mac.setter
    def client_mac(self, client_mac):
        r"""Sets the client_mac of this ClientVersionUser.

        终端MAC地址。

        :param client_mac: The client_mac of this ClientVersionUser.
        :type client_mac: str
        """
        self._client_mac = client_mac

    @property
    def last_login_time(self):
        r"""Gets the last_login_time of this ClientVersionUser.

        最近登录时间（UTC ISO 8601格式）。

        :return: The last_login_time of this ClientVersionUser.
        :rtype: str
        """
        return self._last_login_time

    @last_login_time.setter
    def last_login_time(self, last_login_time):
        r"""Sets the last_login_time of this ClientVersionUser.

        最近登录时间（UTC ISO 8601格式）。

        :param last_login_time: The last_login_time of this ClientVersionUser.
        :type last_login_time: str
        """
        self._last_login_time = last_login_time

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
        if not isinstance(other, ClientVersionUser):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
