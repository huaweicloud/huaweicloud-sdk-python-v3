# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowSpecificVersionRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'api_version': 'str'
    }

    attribute_map = {
        'api_version': 'api_version'
    }

    def __init__(self, api_version=None):
        r"""ShowSpecificVersionRequest

        The model defined in huaweicloud sdk

        :param api_version: **参数解释**： API版本号。 **约束限制**： 不涉及 **取值范围**： 长度为0到10的字符串，例如:V1.0。 **默认取值**： 不涉及 
        :type api_version: str
        """
        
        

        self._api_version = None
        self.discriminator = None

        self.api_version = api_version

    @property
    def api_version(self):
        r"""Gets the api_version of this ShowSpecificVersionRequest.

        **参数解释**： API版本号。 **约束限制**： 不涉及 **取值范围**： 长度为0到10的字符串，例如:V1.0。 **默认取值**： 不涉及 

        :return: The api_version of this ShowSpecificVersionRequest.
        :rtype: str
        """
        return self._api_version

    @api_version.setter
    def api_version(self, api_version):
        r"""Sets the api_version of this ShowSpecificVersionRequest.

        **参数解释**： API版本号。 **约束限制**： 不涉及 **取值范围**： 长度为0到10的字符串，例如:V1.0。 **默认取值**： 不涉及 

        :param api_version: The api_version of this ShowSpecificVersionRequest.
        :type api_version: str
        """
        self._api_version = api_version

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
        if not isinstance(other, ShowSpecificVersionRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
