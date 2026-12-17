# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListI18nsResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'i18ns': 'dict(str, object)',
        'count': 'int'
    }

    attribute_map = {
        'i18ns': 'i18ns',
        'count': 'count'
    }

    def __init__(self, i18ns=None, count=None):
        r"""ListI18nsResponse

        The model defined in huaweicloud sdk

        :param i18ns: **参数解释**: 国际化词条列表。 **取值范围**: 不涉及 
        :type i18ns: dict(str, object)
        :param count: **参数解释**: 国际化词条总数。 **取值范围**: 不涉及 
        :type count: int
        """
        
        super().__init__()

        self._i18ns = None
        self._count = None
        self.discriminator = None

        if i18ns is not None:
            self.i18ns = i18ns
        if count is not None:
            self.count = count

    @property
    def i18ns(self):
        r"""Gets the i18ns of this ListI18nsResponse.

        **参数解释**: 国际化词条列表。 **取值范围**: 不涉及 

        :return: The i18ns of this ListI18nsResponse.
        :rtype: dict(str, object)
        """
        return self._i18ns

    @i18ns.setter
    def i18ns(self, i18ns):
        r"""Sets the i18ns of this ListI18nsResponse.

        **参数解释**: 国际化词条列表。 **取值范围**: 不涉及 

        :param i18ns: The i18ns of this ListI18nsResponse.
        :type i18ns: dict(str, object)
        """
        self._i18ns = i18ns

    @property
    def count(self):
        r"""Gets the count of this ListI18nsResponse.

        **参数解释**: 国际化词条总数。 **取值范围**: 不涉及 

        :return: The count of this ListI18nsResponse.
        :rtype: int
        """
        return self._count

    @count.setter
    def count(self, count):
        r"""Sets the count of this ListI18nsResponse.

        **参数解释**: 国际化词条总数。 **取值范围**: 不涉及 

        :param count: The count of this ListI18nsResponse.
        :type count: int
        """
        self._count = count

    def to_dict(self):
        import warnings
        warnings.warn("ListI18nsResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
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
        if not isinstance(other, ListI18nsResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
