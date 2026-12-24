# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateLaunchTemplateDefaultVersionRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'launch_template_id': 'str',
        'body': 'UpdateLaunchTemplateDefaultVersionRequestBody'
    }

    attribute_map = {
        'launch_template_id': 'launch_template_id',
        'body': 'body'
    }

    def __init__(self, launch_template_id=None, body=None):
        r"""UpdateLaunchTemplateDefaultVersionRequest

        The model defined in huaweicloud sdk

        :param launch_template_id: 模板ID。
        :type launch_template_id: str
        :param body: Body of the UpdateLaunchTemplateDefaultVersionRequest
        :type body: :class:`huaweicloudsdkecs.v2.UpdateLaunchTemplateDefaultVersionRequestBody`
        """
        
        

        self._launch_template_id = None
        self._body = None
        self.discriminator = None

        self.launch_template_id = launch_template_id
        if body is not None:
            self.body = body

    @property
    def launch_template_id(self):
        r"""Gets the launch_template_id of this UpdateLaunchTemplateDefaultVersionRequest.

        模板ID。

        :return: The launch_template_id of this UpdateLaunchTemplateDefaultVersionRequest.
        :rtype: str
        """
        return self._launch_template_id

    @launch_template_id.setter
    def launch_template_id(self, launch_template_id):
        r"""Sets the launch_template_id of this UpdateLaunchTemplateDefaultVersionRequest.

        模板ID。

        :param launch_template_id: The launch_template_id of this UpdateLaunchTemplateDefaultVersionRequest.
        :type launch_template_id: str
        """
        self._launch_template_id = launch_template_id

    @property
    def body(self):
        r"""Gets the body of this UpdateLaunchTemplateDefaultVersionRequest.

        :return: The body of this UpdateLaunchTemplateDefaultVersionRequest.
        :rtype: :class:`huaweicloudsdkecs.v2.UpdateLaunchTemplateDefaultVersionRequestBody`
        """
        return self._body

    @body.setter
    def body(self, body):
        r"""Sets the body of this UpdateLaunchTemplateDefaultVersionRequest.

        :param body: The body of this UpdateLaunchTemplateDefaultVersionRequest.
        :type body: :class:`huaweicloudsdkecs.v2.UpdateLaunchTemplateDefaultVersionRequestBody`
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
        if not isinstance(other, UpdateLaunchTemplateDefaultVersionRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
