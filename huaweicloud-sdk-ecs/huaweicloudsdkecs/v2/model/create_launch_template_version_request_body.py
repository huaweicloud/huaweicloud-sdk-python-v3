# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateLaunchTemplateVersionRequestBody:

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
        'launch_template_version': 'CreateLaunchTemplateVersionRequestBodyLaunchTemplateVersion',
        'dry_run': 'bool'
    }

    attribute_map = {
        'launch_template_id': 'launch_template_id',
        'launch_template_version': 'launch_template_version',
        'dry_run': 'dry_run'
    }

    def __init__(self, launch_template_id=None, launch_template_version=None, dry_run=None):
        r"""CreateLaunchTemplateVersionRequestBody

        The model defined in huaweicloud sdk

        :param launch_template_id: 启动模板id
        :type launch_template_id: str
        :param launch_template_version: 
        :type launch_template_version: :class:`huaweicloudsdkecs.v2.CreateLaunchTemplateVersionRequestBodyLaunchTemplateVersion`
        :param dry_run: 预检，只校验权限等初级信息。
        :type dry_run: bool
        """
        
        

        self._launch_template_id = None
        self._launch_template_version = None
        self._dry_run = None
        self.discriminator = None

        self.launch_template_id = launch_template_id
        self.launch_template_version = launch_template_version
        if dry_run is not None:
            self.dry_run = dry_run

    @property
    def launch_template_id(self):
        r"""Gets the launch_template_id of this CreateLaunchTemplateVersionRequestBody.

        启动模板id

        :return: The launch_template_id of this CreateLaunchTemplateVersionRequestBody.
        :rtype: str
        """
        return self._launch_template_id

    @launch_template_id.setter
    def launch_template_id(self, launch_template_id):
        r"""Sets the launch_template_id of this CreateLaunchTemplateVersionRequestBody.

        启动模板id

        :param launch_template_id: The launch_template_id of this CreateLaunchTemplateVersionRequestBody.
        :type launch_template_id: str
        """
        self._launch_template_id = launch_template_id

    @property
    def launch_template_version(self):
        r"""Gets the launch_template_version of this CreateLaunchTemplateVersionRequestBody.

        :return: The launch_template_version of this CreateLaunchTemplateVersionRequestBody.
        :rtype: :class:`huaweicloudsdkecs.v2.CreateLaunchTemplateVersionRequestBodyLaunchTemplateVersion`
        """
        return self._launch_template_version

    @launch_template_version.setter
    def launch_template_version(self, launch_template_version):
        r"""Sets the launch_template_version of this CreateLaunchTemplateVersionRequestBody.

        :param launch_template_version: The launch_template_version of this CreateLaunchTemplateVersionRequestBody.
        :type launch_template_version: :class:`huaweicloudsdkecs.v2.CreateLaunchTemplateVersionRequestBodyLaunchTemplateVersion`
        """
        self._launch_template_version = launch_template_version

    @property
    def dry_run(self):
        r"""Gets the dry_run of this CreateLaunchTemplateVersionRequestBody.

        预检，只校验权限等初级信息。

        :return: The dry_run of this CreateLaunchTemplateVersionRequestBody.
        :rtype: bool
        """
        return self._dry_run

    @dry_run.setter
    def dry_run(self, dry_run):
        r"""Sets the dry_run of this CreateLaunchTemplateVersionRequestBody.

        预检，只校验权限等初级信息。

        :param dry_run: The dry_run of this CreateLaunchTemplateVersionRequestBody.
        :type dry_run: bool
        """
        self._dry_run = dry_run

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
        if not isinstance(other, CreateLaunchTemplateVersionRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
