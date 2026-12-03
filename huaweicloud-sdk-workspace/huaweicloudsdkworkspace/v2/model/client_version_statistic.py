# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ClientVersionStatistic:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'client_version': 'str',
        'os_type': 'str',
        'user_count': 'int'
    }

    attribute_map = {
        'client_version': 'client_version',
        'os_type': 'os_type',
        'user_count': 'user_count'
    }

    def __init__(self, client_version=None, os_type=None, user_count=None):
        r"""ClientVersionStatistic

        The model defined in huaweicloud sdk

        :param client_version: 客户端版本号。
        :type client_version: str
        :param os_type: 操作系统类型。
        :type os_type: str
        :param user_count: 使用该版本的用户数。
        :type user_count: int
        """
        
        

        self._client_version = None
        self._os_type = None
        self._user_count = None
        self.discriminator = None

        self.client_version = client_version
        self.os_type = os_type
        self.user_count = user_count

    @property
    def client_version(self):
        r"""Gets the client_version of this ClientVersionStatistic.

        客户端版本号。

        :return: The client_version of this ClientVersionStatistic.
        :rtype: str
        """
        return self._client_version

    @client_version.setter
    def client_version(self, client_version):
        r"""Sets the client_version of this ClientVersionStatistic.

        客户端版本号。

        :param client_version: The client_version of this ClientVersionStatistic.
        :type client_version: str
        """
        self._client_version = client_version

    @property
    def os_type(self):
        r"""Gets the os_type of this ClientVersionStatistic.

        操作系统类型。

        :return: The os_type of this ClientVersionStatistic.
        :rtype: str
        """
        return self._os_type

    @os_type.setter
    def os_type(self, os_type):
        r"""Sets the os_type of this ClientVersionStatistic.

        操作系统类型。

        :param os_type: The os_type of this ClientVersionStatistic.
        :type os_type: str
        """
        self._os_type = os_type

    @property
    def user_count(self):
        r"""Gets the user_count of this ClientVersionStatistic.

        使用该版本的用户数。

        :return: The user_count of this ClientVersionStatistic.
        :rtype: int
        """
        return self._user_count

    @user_count.setter
    def user_count(self, user_count):
        r"""Sets the user_count of this ClientVersionStatistic.

        使用该版本的用户数。

        :param user_count: The user_count of this ClientVersionStatistic.
        :type user_count: int
        """
        self._user_count = user_count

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
        if not isinstance(other, ClientVersionStatistic):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
