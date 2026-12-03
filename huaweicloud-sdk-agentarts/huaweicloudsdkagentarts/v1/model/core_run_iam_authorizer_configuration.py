# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreRunIamAuthorizerConfiguration:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'is_permission_check': 'bool'
    }

    attribute_map = {
        'is_permission_check': 'is_permission_check'
    }

    def __init__(self, is_permission_check=None):
        r"""CoreRunIamAuthorizerConfiguration

        The model defined in huaweicloud sdk

        :param is_permission_check: **参数解释**: 是否支持细粒度鉴权。 - true：支持细粒度鉴权 - false：不支持细粒度鉴权 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: false
        :type is_permission_check: bool
        """
        
        

        self._is_permission_check = None
        self.discriminator = None

        if is_permission_check is not None:
            self.is_permission_check = is_permission_check

    @property
    def is_permission_check(self):
        r"""Gets the is_permission_check of this CoreRunIamAuthorizerConfiguration.

        **参数解释**: 是否支持细粒度鉴权。 - true：支持细粒度鉴权 - false：不支持细粒度鉴权 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: false

        :return: The is_permission_check of this CoreRunIamAuthorizerConfiguration.
        :rtype: bool
        """
        return self._is_permission_check

    @is_permission_check.setter
    def is_permission_check(self, is_permission_check):
        r"""Sets the is_permission_check of this CoreRunIamAuthorizerConfiguration.

        **参数解释**: 是否支持细粒度鉴权。 - true：支持细粒度鉴权 - false：不支持细粒度鉴权 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: false

        :param is_permission_check: The is_permission_check of this CoreRunIamAuthorizerConfiguration.
        :type is_permission_check: bool
        """
        self._is_permission_check = is_permission_check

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
        if not isinstance(other, CoreRunIamAuthorizerConfiguration):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
