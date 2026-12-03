# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateCustomVersionConfigRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'version_config_id': 'str',
        'body': 'UpdateCustomVersionConfigReq'
    }

    attribute_map = {
        'version_config_id': 'version_config_id',
        'body': 'body'
    }

    def __init__(self, version_config_id=None, body=None):
        r"""UpdateCustomVersionConfigRequest

        The model defined in huaweicloud sdk

        :param version_config_id: 版本配置ID
        :type version_config_id: str
        :param body: Body of the UpdateCustomVersionConfigRequest
        :type body: :class:`huaweicloudsdkworkspace.v2.UpdateCustomVersionConfigReq`
        """
        
        

        self._version_config_id = None
        self._body = None
        self.discriminator = None

        self.version_config_id = version_config_id
        if body is not None:
            self.body = body

    @property
    def version_config_id(self):
        r"""Gets the version_config_id of this UpdateCustomVersionConfigRequest.

        版本配置ID

        :return: The version_config_id of this UpdateCustomVersionConfigRequest.
        :rtype: str
        """
        return self._version_config_id

    @version_config_id.setter
    def version_config_id(self, version_config_id):
        r"""Sets the version_config_id of this UpdateCustomVersionConfigRequest.

        版本配置ID

        :param version_config_id: The version_config_id of this UpdateCustomVersionConfigRequest.
        :type version_config_id: str
        """
        self._version_config_id = version_config_id

    @property
    def body(self):
        r"""Gets the body of this UpdateCustomVersionConfigRequest.

        :return: The body of this UpdateCustomVersionConfigRequest.
        :rtype: :class:`huaweicloudsdkworkspace.v2.UpdateCustomVersionConfigReq`
        """
        return self._body

    @body.setter
    def body(self, body):
        r"""Sets the body of this UpdateCustomVersionConfigRequest.

        :param body: The body of this UpdateCustomVersionConfigRequest.
        :type body: :class:`huaweicloudsdkworkspace.v2.UpdateCustomVersionConfigReq`
        """
        self._body = body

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
        if not isinstance(other, UpdateCustomVersionConfigRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
