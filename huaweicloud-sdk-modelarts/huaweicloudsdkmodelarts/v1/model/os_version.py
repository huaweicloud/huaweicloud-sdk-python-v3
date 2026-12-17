# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class OsVersion:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'name': 'str',
        'end_of_service': 'str'
    }

    attribute_map = {
        'name': 'name',
        'end_of_service': 'endOfService'
    }

    def __init__(self, name=None, end_of_service=None):
        r"""OsVersion

        The model defined in huaweicloud sdk

        :param name: **参数解释**：系统镜像的名称。 **取值范围**：不涉及。
        :type name: str
        :param end_of_service: **参数解释**：系统镜像的服务到期时间。 **取值范围**：不涉及。
        :type end_of_service: str
        """
        
        

        self._name = None
        self._end_of_service = None
        self.discriminator = None

        if name is not None:
            self.name = name
        if end_of_service is not None:
            self.end_of_service = end_of_service

    @property
    def name(self):
        r"""Gets the name of this OsVersion.

        **参数解释**：系统镜像的名称。 **取值范围**：不涉及。

        :return: The name of this OsVersion.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this OsVersion.

        **参数解释**：系统镜像的名称。 **取值范围**：不涉及。

        :param name: The name of this OsVersion.
        :type name: str
        """
        self._name = name

    @property
    def end_of_service(self):
        r"""Gets the end_of_service of this OsVersion.

        **参数解释**：系统镜像的服务到期时间。 **取值范围**：不涉及。

        :return: The end_of_service of this OsVersion.
        :rtype: str
        """
        return self._end_of_service

    @end_of_service.setter
    def end_of_service(self, end_of_service):
        r"""Sets the end_of_service of this OsVersion.

        **参数解释**：系统镜像的服务到期时间。 **取值范围**：不涉及。

        :param end_of_service: The end_of_service of this OsVersion.
        :type end_of_service: str
        """
        self._end_of_service = end_of_service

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
        if not isinstance(other, OsVersion):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
